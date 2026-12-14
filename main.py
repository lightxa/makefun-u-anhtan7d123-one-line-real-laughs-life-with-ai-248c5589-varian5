"""One funny line about daily life with an AI assistant.

The joke: prompt habits leak into the kitchen. The narrator now briefs
their partner the way they brief a model, and the partner answers with
the model's most recognisable refusal, aimed at the dishes.
"""

LINE = (
    "I now brief my partner like a prompt: 'Be brief, no preamble, "
    "step by step.' He replied, 'As an AI language model, "
    "I don't do dishes.'"
)

MAX_CHARS = 140


def main() -> None:
    import os

    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
