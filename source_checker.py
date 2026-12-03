
import re
import socket
import ipaddress
import requests

from urllib.parse import urlparse


RECOGNIZED_DOMAINS = [
    "who.int",
    "unesco.org",
    "un.org",
    "nasa.gov",
    "cdc.gov",
    "nih.gov",
    "europa.eu",
    "worldbank.org",
    "oecd.org"
]


def extract_urls(text):

    pattern = r'https?://[^\s]+'

    urls = re.findall(pattern, text)

    urls = [
        url.rstrip(".,;:!?)]}")
        for url in urls
    ]

    return list(dict.fromkeys(urls))


def classify_source(url):

    parsed = urlparse(url)
    hostname = (parsed.hostname or "").lower().rstrip(".")

    for domain in RECOGNIZED_DOMAINS:

        if hostname == domain or hostname.endswith("." + domain):

            return {
                "domain": hostname,
                "source_type": "Recognized institution",
                "source_indicator": (
                    "A recognized institutional domain was detected. "
                    "The information still needs verification."
                )
            }

    if hostname.endswith((".gov", ".gov.tn", ".gov.uk")):

        return {
            "domain": hostname,
            "source_type": "Government domain pattern",
            "source_indicator": (
                "A government domain pattern was detected. "
                "Check the exact institution and its information."
            )
        }

    if hostname.endswith((".edu", ".ac.uk")):

        return {
            "domain": hostname,
            "source_type": "Educational domain pattern",
            "source_indicator": (
                "An educational domain pattern was detected. "
                "Check the institution and publication."
            )
        }

    return {
        "domain": hostname,
        "source_type": "Unknown source",
        "source_indicator": (
            "The domain is not in the recognized list. "
            "This does not automatically mean it is unreliable."
        )
    }


def check_url(url):

    source_info = classify_source(url)

    try:

        parsed = urlparse(url)

        if parsed.scheme not in ["http", "https"]:
            raise ValueError("Only HTTP and HTTPS links are accepted.")

        hostname = parsed.hostname

        if not hostname or parsed.username or parsed.password:
            raise ValueError("Invalid URL.")

        # Basic public IP validation
        addresses = socket.getaddrinfo(
            hostname,
            None,
            type=socket.SOCK_STREAM
        )

        for address in addresses:

            ip = ipaddress.ip_address(address[4][0])

            if not ip.is_global:

                return {
                    "url": url,
                    "status": "Blocked",
                    "details": "Non-public network address.",
                    **source_info
                }

        # Normal GET request
        response = requests.get(
            url,
            timeout=15,
            allow_redirects=False,
            headers={
                "User-Agent": "Mozilla/5.0"
            }
        )

        status_code = response.status_code
        response.close()

        if 200 <= status_code < 300:

            status = "Accessible"
            details = "The URL responded successfully."

        elif 300 <= status_code < 400:

            status = "Redirect"
            details = "The URL redirects to another address."

        elif status_code == 403:

            status = "Access restricted"
            details = (
                "The website refused automated access. "
                "This does not mean the source is unreliable."
            )

        else:

            status = "Unavailable"
            details = "HTTP status code: " + str(status_code)

        return {
            "url": url,
            "status": status,
            "details": details,
            **source_info
        }

    except requests.exceptions.Timeout:

        return {
            "url": url,
            "status": "Timeout",
            "details": "The website took too long to respond.",
            **source_info
        }

    except requests.exceptions.RequestException as error:

        return {
            "url": url,
            "status": "Connection Error",
            "details": str(error),
            **source_info
        }

    except Exception as error:

        return {
            "url": url,
            "status": "Error",
            "details": str(error),
            **source_info
        }


def verify_sources(text):

    urls = extract_urls(text)

    results = []

    for url in urls:
        results.append(check_url(url))

    return results
