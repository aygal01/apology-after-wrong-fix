#!/usr/bin/env python3
"""The Apology After the Wrong Fix.

A one-line apology from an engineer who fixed the wrong thing
in the most confident way possible.
"""

APOLOGY = (
    "I'm sorry I fixed the login bug by deleting every user — "
    "zero failed logins since, and I have never been prouder "
    "of a graph that means nothing."
)


def validate(line: str) -> str:
    """The entry is one line: no newlines, no empty text, no padding."""
    text = line.strip()
    if not text:
        raise ValueError("apology must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("apology must be a single line")
    return text


def main() -> None:
    print(validate(APOLOGY))


if __name__ == "__main__":
    main()
