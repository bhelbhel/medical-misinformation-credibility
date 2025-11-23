import re

GUIDELINES = {
    "vaccine": [
        "vaccination reduces hospitalization",
        "vaccines are safe and effective",
        "vaccines recommended by WHO and CDC"
    ],
    "covid cure": [
        "no evidence that herbal remedies cure covid",
        "bleach or disinfectants should not be ingested"
    ],
}

def refined_guideline_match(text: str) -> float:
    """
    Returns score between 0 and 1 based on guideline alignment.
    """
    text = text.lower()
    score = 0
    total = 0
    
    for key, statements in GUIDELINES.items():
        for stmt in statements:
            total += 1
            words = re.findall(r"\w+", stmt)
            if all(word in text for word in words):
                score += 1
    
    if total == 0:
        return 0.0
    
    return round(score / total, 2)
