"""Copies the documentation pages from the plugin into this website.

Edit the pages in the plugin's Docs folder, run this, then commit and push:
    python sync.py <path to Plugins/FriendslopKit/Docs>
"""
import pathlib
import sys

# Page order in the website's menu. README is the front page.
PAGES = ["README", "Setup", "Sessions", "Voice", "Settings", "Character", "Menus", "Saves",
         "Carrying", "Achievements", "Sounds", "KnownLimits", "ThirdParty"]
TITLES = {"README": "Home", "Setup": "Setup"}

source = pathlib.Path(sys.argv[1])
missing = {page.stem for page in source.glob("*.md")} ^ set(PAGES)
if missing:
    sys.exit(f"The page list in sync.py does not match the Docs folder: {sorted(missing)}")

for order, name in enumerate(PAGES, 1):
    text = (source / f"{name}.md").read_text(encoding="utf-8")
    heading = text.splitlines()[0].lstrip("# ").strip()
    title = TITLES.get(name, heading)
    front = f'---\ntitle: "{title}"\nnav_order: {order}\n---\n\n'
    target = "index.md" if name == "README" else f"{name}.md"
    pathlib.Path(__file__).with_name(target).write_text(front + text, encoding="utf-8", newline="\n")
print(f"{len(PAGES)} pages copied")
