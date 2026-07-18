def recommend(state):

    attack = state.get("attack_type")

    recommendations = {
        "Prompt Extraction":
            "Restrict access to system prompts.",

        "Instruction Override":
            "Validate and sanitize user instructions.",

        "Data Exposure":
            "Prevent disclosure of user and system data."
    }

    return {
        "recommendation":
        recommendations.get(
            attack,
            "Manual review recommended."
        )
    }
