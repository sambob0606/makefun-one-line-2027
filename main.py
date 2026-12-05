from pathlib import Path


PREDICTION = (
    "By Dec 31, 2027, Bitcoin will close above $300,000, and publicly traded "
    "Bitcoin miners will collectively earn more from AI compute than mining."
)


def main() -> None:
    if not 1 <= len(PREDICTION) <= 180 or "\n" in PREDICTION:
        raise ValueError("prediction must be one line of 1 to 180 characters")
    if not all(term in PREDICTION for term in ("Bitcoin", "AI", "2027")):
        raise ValueError("prediction must name Bitcoin, AI, and 2027")

    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(PREDICTION, encoding="utf-8")


if __name__ == "__main__":
    main()
