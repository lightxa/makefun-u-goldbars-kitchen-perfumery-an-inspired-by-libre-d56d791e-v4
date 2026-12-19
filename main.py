"""Petitgrain at Dusk: a short DIY perfume recipe entry."""

from pathlib import Path

INGREDIENTS_G = {
    "perfumer's alcohol": 8.50,
    "lavender oil": 0.36,
    "mandarin oil": 0.24,
    "blackcurrant accord": 0.08,
    "petitgrain oil": 0.15,
    "orange blossom accord": 0.18,
    "jasmine accord": 0.13,
    "white musk accord": 0.16,
    "vanilla accord": 0.10,
    "cedarwood oil": 0.06,
    "synthetic ambergris accord": 0.04,
}

ENTRY = """Petitgrain at Dusk (10 g bottle)
Original kitchen-table perfume inspired by Libre's public notes, not its proprietary formula.
Weigh into a glass vial: perfumer's alcohol 8.50 g; lavender oil 0.36 g; mandarin oil 0.24 g; blackcurrant accord 0.08 g; petitgrain oil 0.15 g; orange blossom accord 0.18 g; jasmine accord 0.13 g; white musk accord 0.16 g; vanilla accord 0.10 g; cedarwood oil 0.06 g; synthetic ambergris accord 0.04 g. Total 10.00 g.
Use a 0.01 g scale. Cap, roll one minute, rest dark 10 days rolling daily, then fill a small atomizer. Top: lavender, mandarin, blackcurrant, petitgrain. Heart: lavender, orange blossom, jasmine. Base: musk, vanilla, cedar, ambergris.
Safety: patch-test one spray on inner elbow, wait 24 hours, stop if irritation occurs."""


def main() -> None:
    assert len(ENTRY) <= 800, len(ENTRY)
    assert round(sum(INGREDIENTS_G.values()), 2) == 10.00
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
