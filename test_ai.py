
from ai_analyzer import analyze_content

text = """
According to NASA, space exploration helps
scientists understand the universe.
More information: https://www.nasa.gov
"""

result = analyze_content(text)

print("MAIN CLAIM:")
print(result["main_claim"])

print("\nSOURCE REFERENCE:")
print(result["source_reference"])

print("\nACTUAL EVIDENCE:")
print(result["evidence"])

print("\nMISSING INFORMATION:")
print(result["missing"])

print("\nVERIFICATION STATUS:")
print(result["verification_status"])

print("\nEXPLANATION:")
print(result["explanation"])

