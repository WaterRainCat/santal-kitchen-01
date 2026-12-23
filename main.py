"""Write a Santal 33-inspired DIY perfume formula to /output/entry.txt."""

import os

ENTRY = """Santal Kitchen - inspired by Santal 33 (not affiliated)

10.00 g concentrate
Top: cardamom oil 0.40 g; violet leaf absolute 0.10 g.
Heart: methyl ionone gamma 1.20 g; Hedione 0.80 g; orris butter 0.20 g.
Base: sandalwood oil 3.90 g; Javanol 0.10 g (very potent); Iso E Super 1.00 g; cedarwood Virginia 0.70 g; ethylene brassylate 0.80 g; Ambroxan 0.30 g; cypriol (papyrus-like) 0.30 g; leather base (10% birch tar in DPG) 0.20 g.
Total 10.00 g; sandalwood materials 40%, creamy with faint smoky leather.

Mix: weigh base, heart, then top into glass (0.01 g scale); stir 2 min, warming gently (35C bath) only to melt orris/Ambroxan. Rest concentrate capped 7 days, dark.
Dilute 20%: 2.00 g concentrate + 8.00 g perfumer's ethanol. Macerate 4-6 weeks cool/dark, shake weekly; chill, paper-filter if cloudy, bottle in amber glass.

Safety: follow supplier SDS/IFRA limits; never use concentrate neat. Patch-test spray on inner elbow 24-48 h; stop if irritated. Avoid eyes/broken skin; flammable.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY, end="")


if __name__ == "__main__":
    main()
