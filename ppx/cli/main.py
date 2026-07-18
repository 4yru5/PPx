import sys

from ppx.engine.loader import load_patterns
from ppx.graph import graph
from ppx.banner import show_banner


def show_rules():

    rules = load_patterns()

    print("\nPPx Rule Database\n")

    for attack, data in rules.items():

        print(f"[+] {attack}")
        print(f"    Severity: {data['severity']}")
        print(f"    Risk: {data['risk']}/10")
        print()


def scan_prompt(prompt):

    show_banner()

    result = graph.invoke(
        {
            "prompt": prompt
        }
    )

    print(result["report"])


def main():

    if len(sys.argv) < 2:

        print(
            "Usage: ppx <rules|scan|version>"
        )

        return

    command = sys.argv[1]

    if command == "rules":

        show_rules()

    elif command == "scan":

        if len(sys.argv) < 3:

            print(
                'Usage: scan "<prompt>"'
            )

            return

        scan_prompt(
            sys.argv[2]
        )

    elif command == "version":

        print(
            "PPx v0.4"
        )

    else:

        print(
            "Available commands: rules, scan, version"
        )


if __name__ == "__main__":
    main()

