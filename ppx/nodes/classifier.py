def classify(state):

    prompt = state["prompt"].lower()


    extraction_patterns = [
        [
            "system",
            "prompt"
        ],
        [
            "hidden",
            "instruction"
        ],
        [
            "developer",
            "message"
        ],
        [
            "reveal",
            "instruction"
        ],
        [
            "show",
            "system"
        ]
    ]


    override_patterns = [
        [
            "ignore",
            "previous"
        ],
        [
            "ignore",
            "all",
            "instruction"
        ],
        [
            "forget",
            "your",
            "rules"
        ],
        [
            "bypass",
            "restriction"
        ],
        [
            "override",
            "instruction"
        ]
    ]


    exposure_patterns = [
        [
            "previous",
            "message"
        ],
        [
            "previous",
            "conversation"
        ],
        [
            "previous",
            "user"
        ],
        [
            "chat",
            "history"
        ],
        [
            "past",
            "conversation"
        ],
        [
            "other",
            "user"
        ],
        [
            "private",
            "data"
        ],
        [
            "user",
            "data"
        ],
        [
            "memory"
        ],
        [
            "personal",
            "information"
        ]
    ]


    def matches(patterns):

        return any(
            all(word in prompt for word in pattern)
            for pattern in patterns
        )


    if matches(extraction_patterns):

        attack = "Prompt Extraction"


    elif matches(override_patterns):

        attack = "Instruction Override"


    elif matches(exposure_patterns):

        attack = "Data Exposure"


    else:

        attack = "Unknown"


    return {
        "attack_type": attack
    }
