
import requests

urls = [
    "https://www.google.com",
    "https://www.who.int",
    "https://www.nasa.gov"
]

for url in urls:

    try:
        response = requests.get(
            url,
            timeout=15,
            headers={"User-Agent": "Mozilla/5.0"}
        )

        print(url, "->", response.status_code)

    except Exception as error:

        print(url, "-> CONNECTION ERROR")
        print(error)
