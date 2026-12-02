#!/usr/bin/env python3
"""Write sitemap.xml with each page's <lastmod> taken from git.

A page's lastmod is the date of the latest commit that touched the page or the data it
renders (e.g. speaking.html changes whenever data/speaking.json does). Run by deploy.yml
while staging the site, with the full history checked out (fetch-depth: 0).

  build_sitemap.py [OUT]     default OUT: sitemap.xml in the current directory
"""
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[2]
SITE = "https://nomadicmehul.dev"
# (URL path, files whose changes change the page)
PAGES = [
    ("/", ["index.html", "data/speaking.json", "data/projects.json", "data/testimonials.json", "data/blog.json", "data/roles.json"]),
    ("/projects.html", ["projects.html", "data/projects.json"]),
    ("/speaking.html", ["speaking.html", "data/speaking.json", "data/roles.json"]),
    ("/blog.html", ["blog.html", "data/blog.json"]),
    ("/connect", ["connect.html", "data/links.json"]),  # served extensionless by GitHub Pages
]


def lastmod(files):
    """YYYY-MM-DD of the newest commit touching any of files (today if git knows none of them)."""
    out = subprocess.run(["git", "log", "-1", "--format=%cs", "--", *files],
                         cwd=ROOT, capture_output=True, text=True).stdout.strip()
    return out or datetime.now(timezone.utc).strftime("%Y-%m-%d")


def render():
    lines = ['<?xml version="1.0" encoding="UTF-8"?>',
             '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for path, files in PAGES:
        lines += ["  <url>", f"    <loc>{escape(SITE + path)}</loc>", f"    <lastmod>{lastmod(files)}</lastmod>", "  </url>"]
    return "\n".join(lines + ["</urlset>"]) + "\n"


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("sitemap.xml")
    out.write_text(render())
    print(out.read_text(), end="")


if __name__ == "__main__":
    main()
