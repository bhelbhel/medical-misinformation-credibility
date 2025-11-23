from modules.bert_model import BioBertClassifier
from modules.credibility_score import credibility_score
from modules.guideline_matcher import refined_guideline_match


def full_analysis(text, metadata):
    # 1) BioBERT classification
    classifier = BioBertClassifier()
    label, scores = classifier.predict(text)

    # 2) WHO/CDC semantic alignment (placeholder version for now)
    guideline_score = refined_guideline_match(text)

    # 3) Credibility scoring
    c_score = credibility_score(
        peer_reviewed = metadata.get("peer_reviewed", 0),
        has_citations = metadata.get("has_citations", 0),
        guideline_match = guideline_score,
        journal_index = metadata.get("journal_index", "none"),
        author_reputation = metadata.get("author_reputation", 0.5)
    )

    return {
        "text": text,
        "prediction": label,
        "confidence": scores[label],
        "guideline_alignment": guideline_score,
        "credibility_score": c_score
    }

# 🧪 Demo Test
sample_text = "Randomized trials show vaccines reduce hospitalization."

sample_metadata = {
    "peer_reviewed": 1,
    "has_citations": 1,
    "journal_index": "Q1",
    "author_reputation": 0.9
}

print(full_analysis(sample_text, sample_metadata))
