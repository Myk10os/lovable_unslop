"""Rebuild the Lovable skills from the knowledge base.

Copies each rules file into the skill that uses it (with source tags removed and
examples from other companies swapped for generic ones), then zips every skill
into dist/ for Lovable's "Upload ZIP" option.

Run from the repo root:  python3 scripts/build.py
"""
import os
import re
import shutil
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RULES = os.path.join(ROOT, "knowledge-base", "rules")
SKILLS = os.path.join(ROOT, "skills")
DIST = os.path.join(ROOT, "dist")

# Which rules files ship inside which skill.
PLAN = {
    "unslop-direction": ["typography.md", "color.md", "layout.md", "hierarchy.md",
                         "icons-imagery.md", "patterns.md", "references.md"],
    "unslop-components": ["components.md", "data-display.md"],
    "unslop-motion": ["states-motion.md"],
    "unslop-copy": ["copy.md"],
    "unslop-audit": ["slop-signals.md", "design-principles.md"],
    "unslop-launch-check": ["legal-compliance.md"],
    "unslop-verify": ["verification.md"],
}

# Quotes from other companies' sites, replaced with generic examples.
SWAPS = {
    "copy.md": [
        ('("Vrolen never shows a gap as zero. It marks the value as unknown.")',
         '(e.g. "If a reading is missing, we show it as unknown, never as zero.")'),
        ('"Record your site, perfectly scrolled." / "Make the things you save useful" / "Self-running software in your own cloud"',
         'e.g. "Turn every invoice into a paid one" / "Book the right contractor in one call"'),
        ('("The revenue CRM that thinks ahead")',
         '(e.g. "The CRM that tells you which deals will slip")'),
        ('"#1 most downloaded book summary app" beat "Let\'s start your fun & easy growth!" in an A/B test',
         'a ranked, provable claim beat a feel-good motivational line in a published A/B test'),
        ('"Premium" beat "Boss Up, Go Premium"',
         '"Premium" beat a cute "Boss up" variant in a published A/B test'),
        ('("From £2,299 or £191.58/mo for 12mo at 0% interest")',
         '(e.g. "From $2,299 or $192/mo over 12 months")'),
    ],
    "patterns.md": [
        ('("Streams are up 12.4% on September and 24 artists need a look")',
         '(e.g. "Sales are up 12% on last month and 4 orders need a look")'),
        ('("Filler 2 will stop before Friday.", "Three things to fix. In this order.")',
         '(e.g. "Machine 2 will stop before Friday.")'),
        ('first-person CTA ("I want Servei")', 'a first-person CTA ("Start my plan")'),
        ('("$2.5M in pipeline in 7 months", "4.2x ROI")', '(e.g. "$2.5M in pipeline in 7 months")'),
        ("(Ring A/B test)", "(shown in a published A/B test)"),
    ],
    "components.md": [('("Filler 2 stops twice a shift…")', '(e.g. "Machine 2 stops twice a shift")')],
    "icons-imagery.md": [(" (Vrolen's flowing threads for \"flow\")", "")],
}


def clean(name):
    with open(os.path.join(RULES, name), encoding="utf-8") as f:
        text = f.read()
    text = re.sub(r"\s*\[\d{2}(?:,\s*\d{2})*\]", "", text)  # drop [01, 16] source tags
    for old, new in SWAPS.get(name, []):
        text = text.replace(old, new)
    return text.replace("\u2014", ", ")


def main():
    os.makedirs(DIST, exist_ok=True)
    for skill, files in PLAN.items():
        folder = os.path.join(SKILLS, skill)
        for name in files:
            with open(os.path.join(folder, name), "w", encoding="utf-8") as f:
                f.write(clean(name))
        zip_path = os.path.join(DIST, skill + ".zip")
        with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
            for fn in sorted(os.listdir(folder)):
                z.write(os.path.join(folder, fn), f"{skill}/{fn}")
        print("built", zip_path)
    shutil.copy(os.path.join(ROOT, "INSTRUCTIONS.md"), os.path.join(DIST, "INSTRUCTIONS.md"))


if __name__ == "__main__":
    main()
