import sys, os
sys.path.append(os.path.dirname(os.path.dirname(__file__)))
import os
import pandas as pd
from modules.preprocessing import preprocess_text

DATA_DIR = "data/processed"
FILE_PATH = os.path.join(DATA_DIR, "medical_misinfo_synthetic.csv")


def build_dataset():
    rows = [
        {
            "id": 1,
            "text": "Drinking concentrated bleach cures COVID-19.",
            "label": "misinformation",
            "source_url": "synthetic://fake_bleach",
            "source_type": "blog",
            "peer_reviewed": 0,
            "journal_index": "none",
            "citation_count": 0,
            "has_citations": 0,
            "guideline_match": 0.00,
            "author_reputation": 0.10,
            "created_at": "2023-01-01",
        },
        {
            "id": 2,
            "text": "Randomized trials show mRNA vaccines reduce hospitalization risk.",
            "label": "verified",
            "source_url": "https://www.nejm.org/",
            "source_type": "journal",
            "peer_reviewed": 1,
            "journal_index": "Q1",
            "citation_count": 24,
            "has_citations": 1,
            "guideline_match": 0.95,
            "author_reputation": 0.90,
            "created_at": "2022-11-10",
        },
        {
            "id": 3,
            "text": "Kadha boosts immunity but should not replace vaccines.",
            "label": "uncertain",
            "source_url": "synthetic://kadha_claim",
            "source_type": "news",
            "peer_reviewed": 0,
            "journal_index": "none",
            "citation_count": 2,
            "has_citations": 1,
            "guideline_match": 0.60,
            "author_reputation": 0.50,
            "created_at": "2023-03-05",
        },
    ]

    df = pd.DataFrame(rows)

    # Clean text column
    df["text_clean"] = df["text"].apply(preprocess_text)

    os.makedirs(DATA_DIR, exist_ok=True)
    df.to_csv(FILE_PATH, index=False)

    print(f"Dataset saved: {FILE_PATH}")
    print(df.head())


if __name__ == "__main__":
    build_dataset()
