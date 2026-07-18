def calculate_confidence(state):

    matches = state.get(
        "matched_patterns",
        []
    )

    confidence = min(
        len(matches) * 30,
        100
    )

    return {
        "confidence": confidence
    }
