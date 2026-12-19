"""Kitchen perfumery inspired by Libre entry."""

from pathlib import Path

ENTRY = """Petitgrain at Dusk (10 g bottle)
Original kitchen-table perfume inspired by Libre's public notes, not its proprietary formula.
Weigh into a glass vial: perfumer's alcohol 8.50 g; lavender oil 0.36 g; mandarin oil 0.24 g; blackcurrant accord 0.08 g; petitgrain oil 0.15 g; orange blossom accord 0.18 g; jasmine accord 0.13 g; white musk accord 0.16 g; vanilla accord 0.10 g; cedarwood oil 0.06 g; synthetic ambergris accord 0.04 g. Total 10.00 g.
Use a 0.01 g scale. Cap, roll one minute, rest dark 10 days rolling daily, then fill a small atomizer. Top: lavender, mandarin, blackcurrant, petitgrain. Heart: lavender, orange blossom, jasmine. Base: musk, vanilla, cedar, ambergris.
Safety: patch-test one spray on inner elbow, wait 24 hours, stop if irritation occurs."""


def validate(entry: str) -> None:
    if len(entry) > 800:
        raise ValueError("Perfume recipe must stay within 800 characters")
    for required in ("Total 10.00 g", "patch-test", "lavender", "ambergris"):
        if required not in entry:
            raise ValueError(f"Perfume recipe is missing {required}")


def main() -> None:
    validate(ENTRY)
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(len(ENTRY))


if __name__ == "__main__":
    main()
