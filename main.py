"""Pigeon Pitch, One Line — make.fun entry.

Writes the one-line elevator pitch a city pigeon gives to investors
for its startup to /output/entry.txt.
"""

LINE = (
    "Invest in Coo: we rent out statues as ad space and sell "
    "breadcrumbs by subscription. Traction: 4,000 pigeons, zero "
    "churn \u2014 they can't leave the park."
)


def verify_output() -> bool:
    """Read the written file back as bytes and confirm it matches."""
    with open("/output/entry.txt", "rb") as f:
        return f.read() == LINE.encode("utf-8")


def main() -> None:
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    assert verify_output(), "entry.txt does not match LINE"


if __name__ == "__main__":
    main()
