"""Build the static GitHub Pages site from the Claude Design source.

Usage: python scripts/build.py [design/Main.dc.html] [_site/index.html]

The design file is a Design Component (.dc.html): markup inside <x-dc>,
page styles inside <helmet>, and a small logic class that computes a few
values. This script resolves those values and writes one plain HTML page.
"""
import re
import sys
from pathlib import Path

SRC = Path(sys.argv[1] if len(sys.argv) > 1 else "design/Main.dc.html")
OUT = Path(sys.argv[2] if len(sys.argv) > 2 else "_site/index.html")

TITLE = "Dr. Gary: Smarter Than a Goat"
DESCRIPTION = ("Gary believes what everyone believes. Real research makes him smarter. "
               "Watch along and make sure you're smarter than a goat.")
FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E"
           "%3Ccircle cx='32' cy='32' r='28' fill='%23E8466A' stroke='%231F2A44' stroke-width='6'/%3E"
           "%3Ctext x='32' y='42' text-anchor='middle' font-family='Arial' font-weight='900' "
           "font-size='30' fill='%23FFF4E2'%3EG%3C/text%3E%3C/svg%3E")


def grass_path():
    d = "M0 80 L0 54"
    for x in range(0, 1440, 24):
        d += f" L{x + 12} {14 + ((x * 7) % 26)} L{x + 24} 54"
    return d + " L1440 80 Z"


def fur_path():
    d = "M-72 -124"
    for i in range(12):
        d += f" l6 {-10 if i % 2 else 10} l6 {10 if i % 2 else -10}"
    return d


def main():
    src = SRC.read_text(encoding="utf-8")
    helmet = src[src.index("<helmet>") + 8:src.index("</helmet>")].strip()
    body = src[src.index("</helmet>") + 9:src.index("</x-dc>")].strip()

    # Strip line (the "Real ..." words) is the only list the logic class builds.
    words_match = re.search(r"const words = \[(.*?)\];", src, re.S)
    words = re.findall(r"'([^']*)'", words_match.group(1)) if words_match else []

    body = (body.replace("{{mode}}", "live")
                .replace("{{grassD}}", grass_path())
                .replace("{{furD}}", fur_path()))

    loop = re.search(r'<sc-for list="\{\{ticker\}\}" as="t"[^>]*>\n?(.*?)</sc-for>', body, re.S)
    if loop:
        item = loop.group(1)
        body = body[:loop.start()] + "".join(item.replace("{{t.text}}", w) for w in words) + body[loop.end():]

    leftovers = re.findall(r"\{\{.*?\}\}|<sc-\w+|<dc-import", body)
    if leftovers:
        sys.exit(f"build.py: unresolved template parts {leftovers[:5]}; update the script for the new design.")

    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{TITLE}</title>
<meta name="description" content="{DESCRIPTION}">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="Real research papers, reviewed by a goat in about a minute.">
<link rel="icon" href="{FAVICON}">
{helmet}
<style>html{{scroll-behavior:smooth}}</style>
</head>
<body>
{body}
</body>
</html>
"""
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(html, encoding="utf-8")
    (OUT.parent / ".nojekyll").touch()
    print(f"Built {OUT} ({len(html):,} bytes)")


if __name__ == "__main__":
    main()
