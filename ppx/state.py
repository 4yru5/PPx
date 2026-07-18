from typing import TypedDict


class PPxState(TypedDict):

    prompt: str
    attack_type: str
    matched_patterns: list
    risk_score: float
    confidence: int
    owasp: str
    recommendation: str
    report: str
