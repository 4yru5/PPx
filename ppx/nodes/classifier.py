from ppx.engine.loader import load_patterns


def classify(state):

    prompt = state["prompt"].lower()

    database = load_patterns()

    for attack_type, details in database.items():

        matched = []

        for pattern in details["patterns"]:

            if all(word in prompt for word in pattern):

                matched.append(
                    " ".join(pattern)
                )

        if matched:

            return {
                "attack_type": attack_type,
                "matched_patterns": matched
            }

    return {
        "attack_type": "Unknown",
        "matched_patterns": []
    }
