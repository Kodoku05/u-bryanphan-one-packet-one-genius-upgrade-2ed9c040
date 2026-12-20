import os

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# Entry sentence: exactly 178 characters (gate: one sentence, 1-180 chars).
# One cheap upgrade: Kewpie mayo whisked into hot broth emulsifies like tonkotsu.
SENTENCE = "Whisk a spoon of Kewpie mayo into the scalding broth before adding the noodles, and it blooms into a glossy, tangy golden emulsion that clings to every strand like tonkotsu silk."

os.makedirs(OUTPUT_DIR, exist_ok=True)
with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(SENTENCE)
