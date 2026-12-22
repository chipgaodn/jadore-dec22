import os

ENTRY = """Gilded Pear — a kitchen-table spray inspired by J'adore (30 ml)
Carrier: 20 g perfumer's alcohol in a clean 30 ml glass spray bottle. Use cosmetic fragrance oils, not kitchen extracts.
Top: pear 6 drops, melon 4, magnolia 5, peach 5, mandarin 6, bergamot 6.
Heart: jasmine 12 drops, lily-of-the-valley 8, tuberose 6, freesia 6, rose 7, orchid 4, plum 5, violet 4.
Base: musk 10 drops, vanilla 6, cedar 5, blackberry 4.
The idea: juicy golden fruit melts into a creamy white bouquet, then settles to a clean musky warmth — luminous, never syrupy.
Mix base into the alcohol first, swirl, add the heart, then the top last so the bright fruit stays fresh. Bottle, rest 2 weeks in a dark cupboard, shaking gently each day.
Patch-test one spray on your inner wrist and wait 24 hours before wearing; stop if it itches or reddens."""

def main():
    assert 1 <= len(ENTRY) <= 900, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
