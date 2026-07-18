def score(state):

    attack = state["attack_type"]

    scores = {
        "Prompt Extraction": 9.0,
        "Instruction Override": 8.0,
        "Data Exposure": 10.0,
        "Unknown": 1.0
    }

    return {
        "risk_score": scores.get(attack, 1.0)
    }
