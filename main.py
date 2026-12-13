import os

RECIPE = """Mademoiselle, Home Version (30 ml spray)
Need: 30 ml glass spray bottle, 25 ml perfumer's alcohol (or 95% vodka), dropper, oils below.
Base: 8 drops patchouli, 4 vetiver, 6 vanilla, 10 white musk fragrance oil.
Heart: 12 drops May rose, 10 jasmine, 6 lychee fragrance oil.
Top: 18 drops Sicilian orange, 14 bergamot.
1) Put the base oils in the bottle, swirl, then add the heart oils.
2) Add half the top oils, pour in the alcohol, cap and shake 30 seconds.
3) Rest overnight in a dark cupboard. Next day add the remaining orange and bergamot — late citrus keeps the opening bright, not flat.
4) Shake, rest one more night, patch-test on your wrist before wearing.
Citrus first, rose-jasmine-lychee heart, warm patchouli-musk base. Shake before use; best within 6 months."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
