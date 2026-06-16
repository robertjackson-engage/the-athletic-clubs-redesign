# The Athletic Clubs — Redesign

A first-class static rebuild of [lrac.com](https://www.lrac.com) for The Athletic Clubs
of Little Rock (Little Rock Athletic Club, Little Rock Racquet Club, Downtown Athletic
Club). Modern editorial design system on a deep-teal canvas with the brand's teal/
periwinkle/yellow palette and Oswald display type, the real swirl logo, scroll-reveal
animations, a full-screen menu, member/guest personalization, and a Claude-powered
Club Concierge.

## View locally
```bash
python3 serve.py          # serves docs/ on http://localhost:4175
```
serve.py also proxies the AI concierge using the key in `.env` (gitignored), so it
never ships to the browser. On the static GitHub Pages build, visit any page with
`#ck=YOUR_ANTHROPIC_KEY` once to activate the concierge (stored locally, scrubbed from URL).

## 32 pages
Home, About, Clubs (+ LRAC, LRRC, Downtown), Tennis, Pickleball, Racquetball,
Basketball, Aquatics, Fitness (+ Personal Training), Classes, Therapy, Youth,
Amenities (+ 8 amenity pages), Happenings, Join, Hours, Careers, Member Tools, legal.

## Structure
- `docs/` — built site (GitHub Pages root)  ·  `build.py` — generator  ·  `serve.py` — local server + proxy  ·  `scrape/` — source (gitignored)

Content is The Athletic Clubs' own (verbatim where it sells, sharpened in their
"Play On" voice); photography is from lrac.com. Forms are demo-only.
