import sys

from ppx.banner import show_banner
from ppx.graph import graph


def main():

    show_banner()

    if len(sys.argv) < 2:
        print(
            """
Usage:
python app.py "<prompt to analyze>"
"""
        )
        return


    prompt = sys.argv[1]


    result = graph.invoke(
        {
            "prompt": prompt
        }
    )


    print(result["report"])



if __name__ == "__main__":
    main()
