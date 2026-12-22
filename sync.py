"""Copies the documentation pages from the plugin into this website.

Edit the pages in the plugin's Docs folder, run this, then commit and push:
    python sync.py <path to Plugins/FriendslopKit/Docs>

Each page's name and place in the menu are in _config.yml.
"""
import pathlib
import sys

source = pathlib.Path(sys.argv[1])
site = pathlib.Path(__file__).parent
config = (site / "_config.yml").read_text(encoding="utf-8")

pages = sorted(source.glob("*.md"))
for page in pages:
    # The plugin's README is the website's front page.
    name = "index.md" if page.stem == "README" else page.name
    if f'"{name}"' not in config:
        sys.exit(f"{name} is not in the page list in _config.yml")
    (site / name).write_text(page.read_text(encoding="utf-8"), encoding="utf-8", newline="\n")
print(f"{len(pages)} pages copied")
