"""Write the Kitchen Perfumery entry text to /output/entry.txt.

The recipe is held as structured data -- header lines, fragrance layers,
carrier, and method steps -- and joined deterministically into the entry
text. Amounts are stored in tenths of a gram so the total can be checked
exactly with integer arithmetic: every amount is a multiple of 0.10 g,
which a basic kitchen scale can weigh.
"""

from pathlib import Path

HEADER = (
    "Libre-Inspired Kitchen Perfume (one 10 ml bottle)",
    "My original take on Libre's public notes, not the proprietary "
    "formula. Weigh oils on a kitchen scale; total 10.00 g.",
)

# Each layer: (label, ((ingredient, tenths of a gram), ...)).
# Lavender appears in both the top and the heart, as in the brief.
LAYERS = (
    (
        "Top",
        (
            ("lavender oil", 2),
            ("mandarin oil", 2),
            ("blackcurrant oil", 1),
            ("petitgrain oil", 1),
        ),
    ),
    (
        "Heart",
        (
            ("lavender oil", 2),
            ("orange blossom oil", 3),
            ("jasmine oil", 2),
        ),
    ),
    (
        "Base",
        (
            ("musk oil", 3),
            ("vanilla oil", 2),
            ("cedar oil", 1),
            ("ambergris accord", 1),
        ),
    ),
)

# 8.00 g carrier against 2.00 g fragrance makes a 20% extrait-strength
# blend, so the method warns the reader to spray lightly.
CARRIER = ("perfumer's alcohol", 80)

STEPS = (
    "Mix: pour alcohol into a 10 ml spray bottle; add base, then heart, "
    "then top oils. Cap and swirl until clear.",
    "Macerate: dark, cool cupboard, 14 days, shaking daily. Spray "
    "lightly: a strong 20% blend.",
    "Patch test: dab inside your elbow, wait 24 hours; skip it if skin "
    "stings, itches or reddens. Keep from eyes and flames.",
)

# 2.00 g fragrance + 8.00 g carrier = 10.00 g, i.e. 100 tenths.
TOTAL_TENTHS = 100


def format_amount(tenths: int) -> str:
    """Format tenths of a gram as grams with two decimals, e.g. 2 -> 0.20."""
    return f"{tenths / 10:.2f}"


def format_layer(label: str, ingredients: tuple) -> str:
    parts = [
        f"{name} {format_amount(tenths)} g" for name, tenths in ingredients
    ]
    return f"{label}: " + ", ".join(parts)


def build_entry() -> str:
    """Join the recipe sections into the final entry text."""
    fragrance_tenths = sum(
        tenths for _label, ingredients in LAYERS for _name, tenths in ingredients
    )
    assert fragrance_tenths + CARRIER[1] == TOTAL_TENTHS

    lines = list(HEADER)
    lines.append("")
    lines.extend(format_layer(label, ingredients) for label, ingredients in LAYERS)
    lines.append(f"Carrier: {CARRIER[0]} {format_amount(CARRIER[1])} g")
    lines.append("")
    lines.extend(STEPS)
    return "\n".join(lines) + "\n"


ENTRY = build_entry()


def main() -> None:
    # The grader reads /output/entry.txt; the relative fallback below
    # only exists so the script also runs in a plain local checkout.
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(ENTRY, encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
