def risk_level(pred_label, confidence, guideline_score, credibility):
    """
    Determines risk severity using weighted combined scoring.
    Returns: (badge_text, color)
    
    - pred_label: model prediction (misinformation / verified / uncertain)
    - confidence: model confidence score (0–1)
    - guideline_score: alignment with WHO/CDC (0–1)
    - credibility: source credibility score (0–1)
    """

    # Weighted trust score (higher = safer)
    score = (0.45 * confidence) + (0.35 * credibility) + (0.20 * guideline_score)

    # Decision Logic
    if pred_label == "misinformation" or score < 0.35:
        return "🔴 HIGH RISK", "red"
    elif pred_label == "uncertain" or score < 0.60:
        return "🟡 MEDIUM RISK", "orange"
    else:
        return "🟢 LOW RISK", "green"
