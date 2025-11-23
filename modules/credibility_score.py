def credibility_score(peer_reviewed: int,
                      has_citations: int,
                      guideline_match: float,
                      journal_index: str,
                      author_reputation: float) -> float:
    """
    Weighted credibility scoring for medical sources.
    Returns a score between 0 and 1.
    """

    journal_mapping = {
        "Q1": 1.0,
        "Q2": 0.75,
        "Q3": 0.50,
        "Q4": 0.25,
        "none": 0.0,
    }

    journal_score = journal_mapping.get(journal_index, 0.0)

    score = (
        0.35 * peer_reviewed +
        0.25 * has_citations +
        0.20 * guideline_match +
        0.10 * journal_score +
        0.10 * author_reputation
    )

    return round(score, 3)
