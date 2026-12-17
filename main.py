import os

ENTRY = (
    "Iced matcha latte: sift 4 g ceremonial matcha, add 40 g water at 75°C, and whisk "
    "in a fast W motion for 20 seconds until glossy with fine foam. Stir in 12 g honey "
    "while warm so it dissolves. Fill a glass with 120 g ice and 180 g cold whole milk, "
    "then pour the matcha slowly over a spoon so it layers green on top; stir once to drink. "
    "Tip: water at 70-80°C, never boiling, keeps matcha sweet, and a 1:10 matcha-to-water "
    "ratio whisks smooth without clumps."
)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
path = os.path.join(out, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(ENTRY)
os.chmod(path, 0o644)
