#!/usr/bin/env python3
"""Build the GitHub Pages sitemap from indexable HTML files and existing image entries."""
from __future__ import annotations

import argparse
import subprocess
import sys
import xml.etree.ElementTree as ET
from datetime import date
from pathlib import Path

BASE = "https://shalimoosavi.github.io/moosavi/"
SM = "http://www.sitemaps.org/schemas/sitemap/0.9"
IMG = "http://www.google.com/schemas/sitemap-image/1.1"
ET.register_namespace("", SM)
ET.register_namespace("image", IMG)


def page_url(path: Path) -> str:
    relative = path.as_posix()
    return BASE if relative == "index.html" else BASE + relative


def last_modified(path: Path, fallback: str | None) -> str:
    result = subprocess.run(
        ["git", "log", "-1", "--format=%cs", "--", path.as_posix()],
        check=False, capture_output=True, text=True,
    )
    value = result.stdout.strip()
    if result.returncode == 0 and value:
        date.fromisoformat(value)
        return value
    if fallback:
        date.fromisoformat(fallback)
        return fallback
    raise RuntimeError(f"No git commit date found for {path}; run with --uncommitted-lastmod YYYY-MM-DD")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--uncommitted-lastmod", help="Explicit date for files not yet committed (initial sitemap generation only).")
    args = parser.parse_args()
    sitemap = Path("sitemap.xml")
    image_map: dict[str, list[str]] = {}
    if sitemap.exists():
        old = ET.parse(sitemap).getroot()
        for url_node in old.findall(f"{{{SM}}}url"):
            loc_node = url_node.find(f"{{{SM}}}loc")
            if loc_node is None or not loc_node.text:
                continue
            page = loc_node.text
            image_map[page] = []
            for image_node in url_node.findall(f"{{{IMG}}}image"):
                image_loc = image_node.find(f"{{{IMG}}}loc")
                if image_loc is not None and image_loc.text:
                    image_map[page].append(image_loc.text)

    pages = sorted(p for p in Path(".").rglob("*.html") if ".git" not in p.parts)
    pages = [p for p in pages if p.as_posix() != "404.html" and 'noindex' not in p.read_text(encoding="utf-8").lower()]
    root = ET.Element(f"{{{SM}}}urlset")
    for page in pages:
        url = ET.SubElement(root, f"{{{SM}}}url")
        ET.SubElement(url, f"{{{SM}}}loc").text = page_url(page)
        ET.SubElement(url, f"{{{SM}}}lastmod").text = last_modified(page, args.uncommitted_lastmod)
        images = image_map.get(page_url(page), [])
        if page_url(page) == BASE:
            primary = BASE + "assets/img/og/home.png"
            fallback = BASE + "assets/img/og/home.jpg"
            images = [primary] + [item for item in images if item not in (primary, fallback)] + [fallback]
        for image in images:
            image_node = ET.SubElement(url, f"{{{IMG}}}image")
            ET.SubElement(image_node, f"{{{IMG}}}loc").text = image

    ET.indent(root, space="  ")
    ET.ElementTree(root).write(sitemap, encoding="UTF-8", xml_declaration=True)
    print(f"Generated {sitemap} with {len(pages)} HTML URLs.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (OSError, RuntimeError, ET.ParseError, ValueError) as error:
        print(f"sitemap generation failed: {error}", file=sys.stderr)
        raise SystemExit(1)
