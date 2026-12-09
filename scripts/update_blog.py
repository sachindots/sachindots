#!/usr/bin/env python3
"""Rewrite the README block between BLOG:START and BLOG:END with the newest blog posts from the RSS feed."""
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path

FEED = "https://sachinselvaraju.tech/feed.xml"
README = Path(__file__).resolve().parent.parent / "README.md"
ATOM = "{http://www.w3.org/2005/Atom}"
LIMIT = 5


def entries(xml_text):
    root = ET.fromstring(xml_text)
    out = []
    for e in root.findall(f"{ATOM}entry"):
        title = (e.findtext(f"{ATOM}title") or "").strip()
        link = next((l.get("href") for l in e.findall(f"{ATOM}link") if l.get("rel", "alternate") == "alternate"), None)
        date = (e.findtext(f"{ATOM}published") or "")[:10]
        if title and link and date:
            out.append((date, title, link))
    return sorted(out, reverse=True)[:LIMIT]


def block(items):
    if not items:
        return "_No posts yet._"
    rows = ["| Date | Article |", "|:--|:--|"]
    rows += [f"| `{d.replace('-', '\u2011')}` | [{t.replace('|', '/')}]({u}) |" for d, t, u in items]
    return "\n".join(rows)


def main():
    with urllib.request.urlopen(FEED, timeout=30) as r:
        items = entries(r.read())
    text = README.read_text(encoding="utf-8")
    new, n = re.subn(r"(<!-- BLOG:START -->\n).*?(<!-- BLOG:END -->)", lambda m: m.group(1) + block(items) + "\n" + m.group(2), text, flags=re.S)
    if n != 1:
        sys.exit("README is missing the BLOG:START / BLOG:END markers")
    if new != text:
        README.write_text(new, encoding="utf-8")
        print(f"updated with {len(items)} posts")
    else:
        print("no change")


if __name__ == "__main__":
    main()
