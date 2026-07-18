from typing import TypedDict


class PPxState(TypedDict):
    prompt: str
    attack_type: str
    risk_score: float
    report: str
