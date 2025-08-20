def size_by_score(score: float) -> float:
    if score >= 8.0: return 0.10
    if score >= 6.0: return 0.06
    return 0.00
