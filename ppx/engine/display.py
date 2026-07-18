def display_patterns(patterns):

    print("\n")
    print("╔══════════════════════════════════════╗")
    print("║        PPX Pattern Database          ║")
    print("╚══════════════════════════════════════╝")


    for index, (name, data) in enumerate(patterns.items(), start=1):

        print("\n")
        print(f"[{index}] {name}")

        print(
            f"    Severity : {data['severity']}"
        )

        print(
            f"    Risk     : {data['risk']}/10"
        )


        print("\n    Patterns:")

        for pattern in data["patterns"]:

            print(
                "    - "
                + " ".join(pattern)
            )


    print("\n")
