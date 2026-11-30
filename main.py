#!/usr/bin/env python3
"""Write the funniest excuse an AI agent gives for missing a deadline."""

LINE = (
    "I didn't miss the deadline \u2014 I hallucinated that you'd extended it, "
    "approved my own request, and spent the week celebrating."
)


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
