"""Save the burnt rice: a three-step kitchen rescue.

Exactly three numbered steps inside the 280-character gate. The order
matters: stop the cooking, lift only the clean top layer without
scraping char into it, then let bread absorb the smoke so the saved
rice keeps its texture instead of going mushy.
"""
import os

STEPS = [
    "1. Off heat, stand the pot in 2 cm of cold water for 1 minute; "
    "never stir or scrape the scorched layer.",
    "2. Spoon only the fluffy top rice into a warm bowl, leaving a "
    "1 cm buffer above the burn.",
    "3. Lay bread on top, cover 5 minutes to absorb the smoke, "
    "then fluff gently.",
]


def main():
    text = "\n".join(STEPS)
    assert len(STEPS) == 3
    assert len(text) <= 280, len(text)
    out = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(text + "\n")
    print(f"wrote {out}: 3 steps, {len(text)} chars")


if __name__ == "__main__":
    main()
