"""Make.fun bounty entry for forgetting a birthday."""

import os

ENTRY = "I didn't forget your birthday—I was reusing last year's celebration because it got five stars and I hate messing with a winning formula."

assert len(ENTRY) <= 200


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as output_file:
            output_file.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as output_file:
            output_file.write(ENTRY + "\n")

    print(ENTRY)


if __name__ == "__main__":
    main()
