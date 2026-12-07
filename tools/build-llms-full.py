"""Builds llms-full.txt: every page llms.txt links to, in its order, as one plain-text file for agents.

Run from anywhere after changing any page: python tools/build-llms-full.py
Pictures are dropped (an agent can't see them); links to other pages and files become full GitHub URLs.
"""
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
RAW = "https://raw.githubusercontent.com/Ectobox/EctoboxIgnitionModules/main/"
BLOB = "https://github.com/Ectobox/EctoboxIgnitionModules/blob/main/"

index = (ROOT / "llms.txt").read_text(encoding="utf-8")
pages = re.findall(r"\(" + re.escape(RAW) + r"([^)#]+\.md)\)", index)
intro = index.split("\n## ", 1)[0].rstrip()

picture = re.compile(r"!\[[^\]]*\]\([^)]*\)|<img\b[^>]*>", re.I)
relative = re.compile(r"\]\((?!https?:|mailto:|#)([^)\s]+)\)")

out = [intro, "",
       "This file holds every page llms.txt links to, in full, one after another. Each page starts with a line",
       "`=== <file name> ===` and its address. Pictures are left out.", ""]
for name in dict.fromkeys(pages):
    text = (ROOT / name).read_text(encoding="utf-8")
    text = picture.sub("", text)
    text = relative.sub(lambda m: "](" + BLOB + m.group(1) + ")", text)
    text = re.sub(r"\n{3,}", "\n\n", text).strip()
    out += ["=== " + name + " ===", "Source: " + BLOB + name, "", text, ""]

(ROOT / "llms-full.txt").write_text("\n".join(out), encoding="utf-8", newline="\n")
print(len(dict.fromkeys(pages)), "pages,", sum(len(s) for s in out), "characters")
