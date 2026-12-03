
from analyzer import analyze_text

text = """
Selon une universite en 2024,
une etude montre une amelioration de 25%.
https://example.com
"""

result = analyze_text(text)

print("Score:", result["score"])
print("Level:", result["level"])

print("Positive indicators:")
for item in result["positive"]:
    print("-", item)

print("Warnings:")
for item in result["warnings"]:
    print("-", item)

print("Uncertainties:")
for item in result["uncertainties"]:
    print("-", item)
