"""Kitchen Perfumery entry: an original sandalwood-led formula card."""

import os

TITLE = "Creamy Sandalwood, Cardamom Smoke - 10g Batch"
YIELD = "50.00g at 20% dilution: 10.00g concentrate + 40.00g perfumer's alcohol."

# Each accord: (label, subtotal in grams, ((material, grams), ...))
ACCORDS = (
    ("Top", 1.00, (
        ("cardamom EO", 0.40),
        ("violet leaf absolute", 0.15),
        ("bergamot FCF EO", 0.45),
    )),
    ("Heart", 5.60, (
        ("Australian sandalwood EO", 2.20),
        ("Polysantol", 1.60),
        ("cedarwood EO", 1.10),
        ("orris butter", 0.30),
        ("cypriol/papyrus EO", 0.40),
    )),
    ("Base", 3.40, (
        ("ambroxan", 0.90),
        ("leather accord", 0.50),
        ("white musk", 1.20),
        ("Iso E Super", 0.80),
    )),
)

METHOD = (
    "Method: 1) On a 0.01g scale weigh base, heart, then top into amber glass; "
    "stir 2 min (warm solid orris in its vial). 2) Add alcohol, cap, "
    "shake 30 sec. 3) Maceration: dark, cool, 4 weeks; shake daily week 1, then "
    "twice weekly. 4) Chill 24h, coffee-filter, rest 48h, bottle, label date. "
    "Sandalwood leads; cardamom/violet/iris lift, cypriol/leather add dry smoke."
)

SAFETY = (
    "Safety: obey each supplier's IFRA limit/allergen sheet. Patch test: one "
    "spray, inner elbow, wait 24-48h; stop if red/itchy. Keep from eyes, broken "
    "skin, children, flame - alcohol is flammable."
)


def accord_line(label, subtotal, materials):
    parts = ", ".join(f"{name} {grams:.2f}g" for name, grams in materials)
    return f"{label} ({subtotal:.2f}g): {parts}."


def render():
    lines = [TITLE, YIELD]
    lines.extend(accord_line(*accord) for accord in ACCORDS)
    lines.append(METHOD)
    lines.append(SAFETY)
    return "\n".join(lines) + "\n"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(render())


if __name__ == "__main__":
    main()
