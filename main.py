"""Kitchen Black Opium: a beginner DIY perfume recipe inspired by Black Opium.

The program writes one recipe text (947 characters, at most 1000) to
entry.txt in the output directory (MAKEFUN_OUTPUT_DIR locally, /output
in the grader). The text is a fixed constant with no trailing newline,
so both of the grader's runs write byte-identical output.
"""
import os

TEXT = """Black Opium-inspired perfume, 30 g batch (about 35 ml, 15% strength)
Weigh on a 0.1 g kitchen scale into a clean 50 ml glass bottle:
1.2 g vanilla absolute; 0.9 g coffee absolute (CO2 extract); 0.7 g jasmine absolute; 0.6 g orange blossom absolute; 0.4 g pear accord; 0.3 g patchouli essential oil; 0.3 g cedarwood essential oil; 0.1 g pink pepper essential oil. Concentrate total: 4.5 g.
Add 25.5 g perfumer's alcohol (96% ethanol). Cap and swirl gently until dissolved; if an absolute is thick, stand the sealed bottle in warm (not hot) water for 5 minutes, then swirl again.
Label with the date. Macerate 4 weeks in a dark cupboard, shaking gently once a day for the first week, then let it cure undisturbed 1 more week. If cloudy, pass through a coffee filter into a spray bottle.
Patch test first: spray a little on the inner elbow, wait 24-48 hours, and do not use if it itches, burns or reddens. Keep away from flames, eyes and broken skin."""

def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)  # no trailing newline: both grader runs byte-identical

if __name__ == "__main__":
    main()
