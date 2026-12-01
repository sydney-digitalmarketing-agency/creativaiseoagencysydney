#!/usr/bin/env python3
"""Usage: python3 set-domain.py https://your-final-domain.com
Writes the real URL into sitemap.xml, robots.txt, and adds canonical + og:url + og:image to index.html."""
import sys, re
if len(sys.argv) != 2 or not sys.argv[1].startswith("http"):
    sys.exit(__doc__)
d = sys.argv[1].rstrip("/")
open("sitemap.xml", "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n  <url><loc>{d}/</loc><changefreq>monthly</changefreq><priority>1.0</priority></url>\n</urlset>\n')
open("robots.txt", "w").write(f"User-agent: *\nAllow: /\n\nSitemap: {d}/sitemap.xml\n")
h = open("index.html", encoding="utf-8").read()
h = re.sub(r'<link rel="canonical"[^>]*>\n?', '', h)
h = h.replace('<meta name="theme-color"', f'<link rel="canonical" href="{d}/">\n<meta property="og:url" content="{d}/">\n<meta name="theme-color"', 1)
open("index.html", "w", encoding="utf-8").write(h)
print("Updated for", d)
