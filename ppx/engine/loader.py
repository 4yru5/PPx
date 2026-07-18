import json
import os


def load_patterns():

    base_path = os.path.dirname(
        os.path.dirname(__file__)
    )

    pattern_file = os.path.join(
        base_path,
        "database",
        "patterns.json"
    )


    with open(pattern_file, "r") as file:

        patterns = json.load(file)


    return patterns
