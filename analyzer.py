
import re


def analyze_text(text):

    score = 50

    positive = []
    warnings = []
    uncertainties = []
    details = []

    text_lower = text.lower()

    # 1. Source references
    source_words = [
        "according to", "source", "according",
        "selon", "d'après", "source:"
    ]

    if any(word in text_lower for word in source_words):
        score += 15
        positive.append("A source reference is mentioned.")
        details.append("+15: Source reference detected.")

    # 2. Publication year
    if re.search(r"\b(19|20)\d{2}\b", text):
        score += 10
        positive.append("A publication year is present.")
        details.append("+10: Publication year detected.")

    # 3. Institution
    institutions = [
        "university", "université", "universite",
        "institute", "institut", "organization",
        "organisation", "research center",
        "centre de recherche", "who", "unesco"
    ]

    if any(word in text_lower for word in institutions):
        score += 10
        positive.append("An institution is mentioned.")
        details.append("+10: Institution detected.")

    # 4. Numerical information
    if re.search(r"\d+", text):
        score += 10
        positive.append("Numerical data is present.")
        details.append("+10: Numerical data detected.")

    # 5. URL
    if re.search(r"https?://|www\.", text_lower):
        score += 10
        positive.append("A link is present.")
        details.append("+10: Link detected.")

    # 6. Sensational language
    sensational_words = [
        "miracle", "miraculous", "incredible",
        "secret", "guaranteed", "shocking",
        "incroyable", "miraculeux", "garanti",
        "choquant"
    ]

    if any(word in text_lower for word in sensational_words):
        score -= 15
        warnings.append("Sensational language detected.")
        details.append("-15: Sensational language detected.")

    # 7. Absolute statements
    absolute_words = [
        "always", "never", "everyone", "nobody",
        "all", "none", "toujours", "jamais",
        "tout le monde", "aucun"
    ]

    if any(word in text_lower for word in absolute_words):
        score -= 15
        warnings.append("Absolute statements detected.")
        details.append("-15: Absolute statements detected.")

    # Keep score between 0 and 100
    score = max(0, min(100, score))

    # Classification
    if score >= 70:
        level = "MANY POSITIVE INDICATORS"
    elif score >= 40:
        level = "NEEDS VERIFICATION"
    else:
        level = "FEW POSITIVE INDICATORS"

    # Uncertainties
    uncertainties.append(
        "The score measures textual indicators, not factual truth."
    )

    uncertainties.append(
        "The presence of a source or institution does not prove reliability."
    )

    uncertainties.append(
        "Human verification is still necessary."
    )

    return {
        "score": score,
        "level": level,
        "positive": positive,
        "warnings": warnings,
        "uncertainties": uncertainties,
        "details": details
    }
