"""Entry: excuse for missing the 9 AM call.

No alarm-clock or traffic cliche: he was awake, made coffee
like a person with time, and sat down seven minutes late
holding both the coffee and the confidence. Believable because
everyone has lived that exact seven minutes.
"""
import os

TEXT = (
    "Sorry I missed the 9 AM call — I was up at 8:40, made coffee "
    "like a man with time, and sat down at 9:07 holding both."
)


def main():
    assert "\n" not in TEXT and len(TEXT) <= 200, len(TEXT)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
