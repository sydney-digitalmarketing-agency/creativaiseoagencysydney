# Creativ AI SEO Agency Sydney: static website

Plain HTML/CSS/JS. No build step.

## Structure
- `index.html` homepage (all 23 sections, SEO metadata, JSON-LD)
- `404.html` custom error page (Render serves it automatically)
- `assets/css/style.css`, `assets/js/main.js`
- `assets/img/creativ-logo.png` original logo, unmodified
- `robots.txt`, `sitemap.xml`, `set-domain.py`

## Deploy on Render (Static Site)
1. Put the folder in a Git repo (or use Render's Git-based flow) and choose **New > Static Site**.
2. Build Command: leave empty (or `echo "no build"`).
3. Publish Directory: `.`
4. Deploy.

## After you know the live URL
`sitemap.xml` currently uses `https://creativaiseoagencysydney.onrender.com/` as an assumed Render address. Once the real URL is known, run:

    python3 set-domain.py https://your-real-url

This updates the sitemap, adds the Sitemap line to robots.txt and adds canonical and og:url tags. Canonical and og:image were intentionally not hard-coded earlier because the URL was unknown.
