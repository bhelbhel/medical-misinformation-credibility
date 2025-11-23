import re

medical_keywords = [
    "virus", "covid", "vaccine", "vaccination", "immunity", "mask",
    "infection", "flu", "cancer", "herbal", "homeopathy", "5g",
    "bleach", "disinfectant", "dose", "treatment", "clinic",
    "disease", "hospitalization", "pandemic", "cure", "mental",
    "medicine", "therapy", "radiation", "immune"
]

def highlight_keywords(text):
    highlighted = text
    for word in medical_keywords:
        pattern = r"\b{}\b".format(re.escape(word))
        highlighted = re.sub(pattern, f"**`{word}`**", highlighted, flags=re.IGNORECASE)
    return highlighted
