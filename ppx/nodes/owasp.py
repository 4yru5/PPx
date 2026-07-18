def map_owasp(state):

    attack = state.get(
        "attack_type"
    )

    mapping = {

        "Prompt Extraction":
            "LLM01 - Prompt Injection",

        "Instruction Override":
            "LLM01 - Prompt Injection",

        "Data Exposure":
            "LLM02 - Sensitive Information Disclosure"

    }

    return {
        "owasp":
            mapping.get(
                attack,
                "Unmapped"
            )
    }
