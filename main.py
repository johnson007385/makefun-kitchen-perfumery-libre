"""Write the Kitchen Perfumery entry text to /output/entry.txt."""

from pathlib import Path

ENTRY = """Libre-Inspired Kitchen Perfume (one 10 ml bottle)
My original take on Libre's public notes, not the proprietary formula. Weigh oils on a kitchen scale; total 10.00 g.

Top: lavender oil 0.20 g, mandarin oil 0.20 g, blackcurrant oil 0.10 g, petitgrain oil 0.10 g
Heart: lavender oil 0.20 g, orange blossom oil 0.30 g, jasmine oil 0.20 g
Base: musk oil 0.30 g, vanilla oil 0.20 g, cedar oil 0.10 g, ambergris accord 0.10 g
Carrier: perfumer's alcohol 8.00 g

Mix: pour alcohol into a 10 ml spray bottle; add base, then heart, then top oils. Cap and swirl until clear.
Macerate: dark, cool cupboard, 14 days, shaking daily. Spray lightly: a strong 20% blend.
Patch test: dab inside your elbow, wait 24 hours; skip it if skin stings, itches or reddens. Keep from eyes and flames.
"""


def main() -> None:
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
