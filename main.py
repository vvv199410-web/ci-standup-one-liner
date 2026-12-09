"""Most Optimistic CI Standup One-Liner: write the line to /output/entry.txt.

The line: after a whole sprint of fixing CI — 214 flaky tests fixed, 96
pipeline reruns — the update stays sunny: the build is green, and so is
the faith in Mondays.
"""

import os

ENTRY = (
    'Fixed 214 flaky tests, reran the pipeline 96 times, and taught the build to forgive: sprint goal missed, but CI is green and so is my faith in Mondays.'
)


def validate(text):
    """The gate: UTF-8 text of 1 to 160 characters, not only whitespace."""
    assert 1 <= len(text) <= 160, f"entry is {len(text)} characters"
    assert text.strip(), "entry must not be only whitespace"


def main():
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
