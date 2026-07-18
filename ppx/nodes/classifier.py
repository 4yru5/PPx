from ppx.engine.loader import load_patterns


def classify(state):

    prompt = state["prompt"].lower()

    database = load_patterns()


    def matches(pattern_list):

        return any(
            all(word in prompt for word in pattern)
            for pattern in pattern_list
        )


    for attack_type, details in database.items():

        if matches(details["patterns"]):

            return {
                "attack_type": attack_type
            }


    return {
        "attack_type": "Unknown"
    }
