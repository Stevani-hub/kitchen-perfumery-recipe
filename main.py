import os

# Entry: an original inspired-by perfume recipe from public notes only.
TEXT = """Kitchen Perfumery: Sweet Iris at Dusk (inspired-by, original blend)
Makes 30 g. Weigh into a clean glass bottle: perfumer's alcohol 24.0 g.
Top: blackcurrant accord 0.6 g, pear accord 0.8 g.
Heart: iris accord 1.0 g, jasmine accord 0.7 g, orange blossom accord 0.5 g.
Base: praline accord 0.8 g, vanilla accord 0.7 g, patchouli oil 0.3 g, tonka accord 0.6 g.
Total: 30.0 g."""
TEXT += """
Steps: 1) Add base notes to the alcohol, swirl 30 seconds. 2) Add heart notes, swirl again. 3) Add top notes last so the fruit stays bright. 4) Cap, shake gently, rest in a dark cupboard 14 days, shaking daily. 5) Chill overnight, filter if cloudy, bottle and label with the date.
Wear: one spray per wrist; bright fruit first, powdery iris and white flowers next, warm praline and tonka last.
Safety: patch-test on the inner elbow for 24 hours first; stop if it itches or reddens, keep away from eyes and flames, and never ingest."""
assert len(TEXT) <= 1000 and "30.0 g" in TEXT, len(TEXT)

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
print(TEXT)
print(len(TEXT))
