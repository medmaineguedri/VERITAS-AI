
from source_checker import verify_sources

text = """
For more information visit:
https://www.wikipedia.org
"""

results = verify_sources(text)

if results:

    for result in results:
        print("URL:", result["url"])
        print("Status:", result["status"])
        print("Details:", result["details"])
        print("--------------------")

else:
    print("No URLs detected.")
