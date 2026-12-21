import os

# Winner style: short, one clean twist, conversational voice.
# Plain setup, logic punch in the last three words ("true yesterday"),
# instantly sayable to a boss, no traffic/alarm cliche.
LINE = (
    "Sorry, I thought the meeting was tomorrow, "
    "which was technically true yesterday."
)

GATE_MAX = 150
MAX_WORDS = 20


def main():
    """Write the one-sentence excuse where the grader reads it."""
    assert 1 <= len(LINE) <= GATE_MAX, len(LINE)
    assert len(LINE.split()) <= MAX_WORDS, len(LINE.split())
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(out, 0o644)


if __name__ == "__main__":
    main()
