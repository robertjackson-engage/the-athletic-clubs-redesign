#!/usr/bin/env python3
# THE ATHLETIC CLUBS (Little Rock) — static site generator
import os, time

OUT = os.path.join(os.path.dirname(__file__), "docs")
IMG = "assets/img"
V = str(int(time.time()))

LOGO_SVG = open(os.path.join(OUT, "assets/img/tac-mark.svg")).read()
CONTENT = os.path.join(os.path.dirname(__file__), "content")

import glob as _glob, re as _re


def _parse_md(path):
    """Parse a Markdown file with frontmatter → (meta dict, body html)."""
    raw = open(path, encoding="utf-8").read()
    meta, body = {}, raw
    m = _re.match(r"^---\s*\n(.*?)\n---\s*\n?(.*)$", raw, _re.S)
    if m:
        for line in m.group(1).split("\n"):
            if ":" in line:
                k, _, v = line.partition(":")
                meta[k.strip()] = v.strip().strip('"').strip("'")
        body = m.group(2)
    return meta, _md_to_html(body.strip())


def _md_to_html(md):
    """Minimal, safe Markdown → HTML (headings, bold, italic, links, lists, paragraphs)."""
    md = md.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    out, lines, i = [], md.split("\n"), 0
    while i < len(lines):
        ln = lines[i]
        if _re.match(r"^\s*[-*]\s+", ln):
            items = []
            while i < len(lines) and _re.match(r"^\s*[-*]\s+", lines[i]):
                items.append("<li>" + _inline(_re.sub(r"^\s*[-*]\s+", "", lines[i])) + "</li>"); i += 1
            out.append("<ul>" + "".join(items) + "</ul>"); continue
        h = _re.match(r"^(#{1,4})\s+(.*)$", ln)
        if h:
            lvl = len(h.group(1)); out.append(f"<h{lvl+1}>{_inline(h.group(2))}</h{lvl+1}>"); i += 1; continue
        if ln.strip() == "":
            i += 1; continue
        para = [ln]; i += 1
        while i < len(lines) and lines[i].strip() and not _re.match(r"^(#{1,4}\s|\s*[-*]\s)", lines[i]):
            para.append(lines[i]); i += 1
        out.append("<p>" + _inline(" ".join(para)) + "</p>")
    return "\n".join(out)


def _inline(t):
    t = _re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    t = _re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", t)
    t = _re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)
    return t


def load_collection(folder):
    """Load every .md in content/<folder>, newest first by date."""
    items = []
    for p in _glob.glob(os.path.join(CONTENT, folder, "*.md")):
        meta, body = _parse_md(p)
        meta["_slug"] = os.path.splitext(os.path.basename(p))[0]
        meta["_body"] = body
        items.append(meta)
    items.sort(key=lambda m: m.get("date", ""), reverse=True)
    return items


def cms_img(path):
    """Normalize a CMS-stored media path (/assets/img/x.jpg) to a root-relative URL."""
    return (path or "").lstrip("/") or f"{IMG}/community_little_rock_athletic.jpg"


def cms_link(path):
    """Normalize a CMS-stored internal link (/join.html) for use on root-level pages."""
    p = (path or "#").strip()
    if p.startswith(("http", "#", "mailto:", "tel:")):
        return p
    return p.lstrip("/") or "#"


def fix_subpaths(html):
    """For pages served from /blog/, rewrite root-absolute CMS links/media to ../ ."""
    html = _re.sub(r'(href|src)="/(?!/)', r'\1="../', html)
    return html


def fmt_date(d):
    months = ["", "Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    m = _re.match(r"(\d{4})-(\d{2})-(\d{2})", d or "")
    return f"{months[int(m.group(2))]} {int(m.group(3))}, {m.group(1)}" if m else (d or "")


def brand_logo(cls=""):
    return (f'<span class="brand__lockup {cls}">{LOGO_SVG}'
            f'<span class="brand__name"><em>The</em> Athletic Clubs</span></span>')


NAV = [
    ("Clubs", "clubs.html"),
    ("Tennis", "tennis.html"),
    ("Pickleball", "pickleball.html"),
    ("Fitness", "fitness.html"),
    ("Aquatics", "aquatics.html"),
    ("Amenities", "amenities.html"),
]

MENU = [
    ("Home", "index.html"),
    ("Our Clubs", "clubs.html"),
    ("Little Rock Athletic Club", "lrac.html"),
    ("Little Rock Racquet Club", "lrrc.html"),
    ("Downtown Athletic Club", "downtown.html"),
    ("Tennis", "tennis.html"),
    ("Pickleball", "pickleball.html"),
    ("Racquetball", "racquetball.html"),
    ("Basketball", "basketball.html"),
    ("Aquatics", "aquatics.html"),
    ("Fitness", "fitness.html"),
    ("Personal Training", "personal-training.html"),
    ("Group Classes", "classes.html"),
    ("Therapy &amp; Massage", "therapy.html"),
    ("Youth", "youth.html"),
    ("Amenities", "amenities.html"),
    ("Happenings", "happenings.html"),
    ("Blog", "blog.html"),
    ("About", "about.html"),
    ("Hours", "hours.html"),
    ("Careers", "careers.html"),
    ("Join Now", "join.html"),
]


def head(title, desc):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Oswald:wght@400;500;600;700&family=Barlow:ital,wght@0,300;0,400;0,500;0,600;1,400&family=Instrument+Serif:ital@0;1&display=swap" rel="stylesheet">
<link rel="icon" type="image/svg+xml" href="{IMG}/tac-mark.svg">
<link rel="stylesheet" href="assets/css/main.css?v={V}">
<script>(function(){{try{{
  if(sessionStorage.getItem("tac-intro"))document.documentElement.classList.add("no-preloader");
  var v=localStorage.getItem("tac-view");
  document.documentElement.setAttribute("data-view", v==="member"?"member":"guest");
  if(v||sessionStorage.getItem("tac-view-skip"))document.documentElement.classList.add("has-view");
}}catch(e){{}}}})();</script>
</head>
<body>
<div class="preloader" aria-hidden="true">
  <div class="preloader__mark">{LOGO_SVG}</div>
  <div class="preloader__sub">Play On</div>
  <div class="preloader__bar"><i></i></div>
  <div class="preloader__count">0</div>
</div>
"""


def header_html(active=""):
    AC = ' class="is-active"'
    links = "".join(f'<a href="{h}"{AC if h==active else ""}>{l}</a>' for l, h in NAV)
    menu_links = "".join(f'<a href="{h}"><span class="idx">{i:02d}</span>{l}</a>' for i, (l, h) in enumerate(MENU, 1))
    return f"""
<header class="site-header">
  <div class="site-header__inner">
    <a class="brand" href="index.html" aria-label="The Athletic Clubs — home">{brand_logo()}</a>
    <nav class="nav-desktop" aria-label="Primary">{links}</nav>
    <div class="header-cta">
      <div class="view-toggle" role="group" aria-label="View site as">
        <button type="button" data-view-set="guest">Guest</button>
        <button type="button" data-view-set="member">Member</button>
      </div>
      <a class="btn btn--sm only-guest header-pricing" href="join.html#trial">Free Trial</a>
      <a class="btn btn--solid btn--sm only-guest" href="join.html">Join Now</a>
      <a class="btn btn--solid btn--sm only-member" href="classes.html">Class Schedule</a>
      <button class="menu-toggle" aria-expanded="false" aria-label="Open menu">
        <span>Menu</span><span class="menu-toggle__icon"><i></i><i></i></span>
      </button>
    </div>
  </div>
</header>
<div class="menu-overlay" role="dialog" aria-label="Site menu">
  <div class="menu-overlay__grid">
    <nav class="menu-list" aria-label="All pages">{menu_links}</nav>
    <aside class="menu-side">
      <div class="menu-side__pass">
        <p>Where commitment meets community. <em>Come Play On.</em></p>
        <a class="btn btn--solid btn--sm" href="join.html">Join Now <span class="arr">→</span></a>
      </div>
      <div class="menu-side__group">
        <h6>Three Clubs</h6>
        <a href="lrac.html">Little Rock Athletic Club</a>
        <a href="lrrc.html">Little Rock Racquet Club</a>
        <a href="downtown.html">Downtown Athletic Club</a>
      </div>
      <div class="menu-side__group">
        <h6>Talk to us</h6>
        <a href="tel:5012253600">(501) 225-3600</a>
        <a href="about.html#contact">Contact &amp; locations</a>
      </div>
    </aside>
  </div>
</div>
<main id="mainContent">
"""


def footer_html():
    return f"""
</main>
<footer class="site-footer">
  <div class="wrap">
    <div class="site-footer__top">
      <div class="site-footer__brand">
        <a class="brand brand--footer" href="index.html">{brand_logo()}</a>
        <p>Three Little Rock clubs, one community. Where commitment meets community — come Play On.</p>
        <div class="socials">
          <a href="https://www.facebook.com/LittleRockAthleticClub" aria-label="Facebook">FB</a>
          <a href="https://www.instagram.com/littlerockathleticclub" aria-label="Instagram">IG</a>
          <a href="https://www.youtube.com/" aria-label="YouTube">YT</a>
        </div>
      </div>
      <div>
        <h5>Move</h5>
        <div class="site-footer__links">
          <a href="tennis.html">Tennis</a>
          <a href="pickleball.html">Pickleball</a>
          <a href="racquetball.html">Racquetball</a>
          <a href="basketball.html">Basketball</a>
          <a href="aquatics.html">Aquatics</a>
          <a href="fitness.html">Fitness</a>
          <a href="classes.html">Group Classes</a>
        </div>
      </div>
      <div>
        <h5>Club Life</h5>
        <div class="site-footer__links">
          <a href="amenities.html">Amenities</a>
          <a href="therapy.html">Therapy &amp; Massage</a>
          <a href="youth.html">Youth &amp; Camps</a>
          <a href="happenings.html">Happenings</a>
          <a href="blog.html">Blog</a>
          <a href="about.html">About</a>
          <a href="hours.html">Hours</a>
          <a href="careers.html">Careers</a>
        </div>
      </div>
      <div class="site-footer__contact">
        <h5>Visit &amp; Join</h5>
        <a class="tel" href="tel:5012253600">(501) 225-3600</a>
        <a href="about.html#contact">Talk to us</a>
        <a href="join.html">Membership options</a>
        <form class="news-form" data-demo>
          <input type="email" placeholder="Join our newsletter" aria-label="Email address" required>
          <button type="submit">Join</button>
        </form>
      </div>
    </div>
  </div>
  <div class="site-footer__mega" aria-hidden="true">PLAY ON</div>
  <div class="wrap">
    <div class="site-footer__bottom">
      <span>©2026 The Athletic Clubs · Little Rock, Arkansas. All Rights Reserved.</span>
      <div class="legal">
        <a href="about.html#contact">Contact</a>
        <a href="careers.html">Careers</a>
        <a href="privacy.html">Privacy</a>
        <a href="terms.html">Terms</a>
      </div>
    </div>
  </div>
</footer>
<script src="assets/js/main.js?v={V}"></script>
<script src="assets/js/chat-config.js?v={V}"></script>
<script src="assets/js/chat.js?v={V}" defer></script>
</body>
</html>
"""


def hero(kicker, lines, sub="", img=None, video=None, poster=None, crumb=None, actions=None, meta=None, page=False):
    lns = "".join(f'<span class="ln"><span style="transition-delay:{0.12+i*0.09:.2f}s">{ln}</span></span>' for i, ln in enumerate(lines))
    media = (f'<video src="{video}" poster="{poster or ""}" autoplay muted loop playsinline></video>' if video
             else (f'<img src="{img}" alt="" fetchpriority="high">' if img else ""))
    acts = ""
    if actions:
        acts = '<div class="hero__actions">'
        for a in actions:
            extra = (" " + a[3]) if len(a) > 3 else ""
            cls = ("btn btn--solid" if a[2] else "btn") + extra
            acts += f'<a class="{cls}" href="{a[1]}">{a[0]} <span class="arr">→</span></a>'
        acts += "</div>"
    crumb_html = f'<div class="hero__crumb"><div><a href="index.html">Home</a> &nbsp;/&nbsp; {crumb}</div></div>' if crumb else ""
    meta_html = ('<div class="hero__meta">' + "".join(f"<span>{m}</span>" for m in meta) + "</div>") if meta else ""
    sub_html = f'<p class="hero__sub">{sub}</p>' if sub else ""
    return f"""
<section class="hero{' hero--page' if page else ''}">
  <div class="hero__media">{media}</div>
  {crumb_html}
  <div class="hero__inner">
    <p class="hero__kicker">{kicker}</p>
    <h1 class="hero__title">{lns}</h1>
    {sub_html}{acts}
  </div>
  {meta_html}
  <div class="hero__scroll" aria-hidden="true"></div>
</section>
"""


def marquee(words, accent=False, ghost=False):
    cls = "marquee" + (" marquee--accent" if accent else "") + (" marquee--ghost" if ghost else "")
    seg = "".join(f"<span>{w} <i>●</i></span>" for w in words)
    return f'\n<div class="{cls}" aria-hidden="true"><div class="marquee__track">{seg}</div><div class="marquee__track">{seg}</div></div>\n'


def stats_band(items, light=False):
    cells = "".join(f"""
      <div class="stat"><div class="stat__num"><span data-count="{n}">0</span><span class="sfx">{s}</span></div>
      <div class="stat__label">{l}</div></div>""" for n, s, l in items)
    return f'\n<section class="section--flush{" section--light" if light else ""}"><div class="stats"><div class="wrap" style="padding:0"><div class="stats__grid">{cells}</div></div></div></section>\n'


def split(eyebrow, num, title, paras, img, alt, rev=False, cta=None, tag=None, light=False, wide=False):
    body = "".join(f'<p class="body-copy">{p}</p>' for p in paras)
    cta_html = f'<div class="split__cta"><a class="inline-link" href="{cta[1]}">{cta[0]} →</a></div>' if cta else ""
    tag_html = f'<span class="tag">{tag}</span>' if tag else ""
    return f"""
<section class="section{' section--light' if light else ''}">
  <div class="wrap"><div class="split{' split--rev' if rev else ''}">
    <div class="split__media{' split__media--wide' if wide else ''} reveal-img"><img src="{img}" alt="{alt}" loading="lazy">{tag_html}</div>
    <div class="split__body">
      <p class="eyebrow"><span class="num">{num}</span> {eyebrow}</p>
      <h2 class="h-display" style="font-size:clamp(30px,3.8vw,58px)">{title}</h2>
      <div class="reveal">{body}{cta_html}</div>
    </div>
  </div></div>
</section>
"""


def cta_band(title_html, text, img, primary=("Join Now", "join.html"), secondary=("Free Trial", "join.html#trial")):
    sec = f'<a class="btn" href="{secondary[1]}">{secondary[0]} <span class="arr">→</span></a>' if secondary else ""
    return f"""
<section class="cta-band">
  <div class="cta-band__media"><img src="{img}" alt="" loading="lazy"></div>
  <div class="wrap">
    <h2 class="reveal">{title_html}</h2><p class="reveal">{text}</p>
    <div class="hero__actions reveal"><a class="btn btn--solid" href="{primary[1]}">{primary[0]} <span class="arr">→</span></a>{sec}</div>
  </div>
</section>
"""


def form_section(sec_id, num, eyebrow, title_html, text, btn, light=True, extra="", locs=("Little Rock Athletic Club", "Little Rock Racquet Club", "Downtown Athletic Club")):
    fields = [("text", "first", "First name"), ("text", "last", "Last name"), ("email", "email", "Email address"), ("tel", "phone", "Phone")]
    f_html = "".join(f'<div class="field"><input type="{t}" name="{n}" id="{sec_id}-{n}" placeholder=" " required><label for="{sec_id}-{n}">{l}</label></div>' for t, n, l in fields)
    opts = "".join(f"<option>{o}</option>" for o in locs)
    return f"""
<section class="section{' section--light' if light else ''}" id="{sec_id}">
  <div class="wrap"><div class="intro-grid">
    <div>
      <p class="eyebrow"><span class="num">{num}</span> {eyebrow}</p>
      <h2 class="h-display reveal" style="font-size:clamp(34px,4.6vw,72px)">{title_html}</h2>
      <p class="lede reveal" style="margin-top:28px">{text}</p>{extra}
    </div>
    <div class="intro-grid__right reveal"><form class="form-grid" data-demo>{f_html}
      <div class="field field--full"><select name="club" id="{sec_id}-club" aria-label="Club of interest"><option value="">&nbsp;</option>{opts}</select><label for="{sec_id}-club">Club of interest</label></div>
      <button class="btn {'btn--dark' if light else ''} field--full" type="submit" style="justify-content:center">{btn} <span class="arr">→</span></button>
    </form><p class="form-note">We'll be in touch by phone, email or text. No commitment — we're just listening.</p></div>
  </div></div>
</section>
"""


def accordion(items, open_first=True):
    out = '<div class="acc reveal">'
    for i, (q, a) in enumerate(items):
        op = open_first and i == 0
        op_cls = " is-open" if op else ""
        op_style = ' style="max-height:800px"' if op else ""
        out += f'<div class="acc__item{op_cls}"><button class="acc__head" aria-expanded="{str(op).lower()}"><h3>{q}</h3><span class="acc__icon"></span></button><div class="acc__body"{op_style}><div class="acc__body-inner">{a}</div></div></div>'
    return out + "</div>"


def page(filename, title, desc, active, body):
    with open(os.path.join(OUT, filename), "w") as f:
        f.write(head(title, desc) + header_html(active) + body + footer_html())
    print("built", filename)


# ============================================================ shared
view_chooser = f"""
<div class="view-chooser" role="dialog" aria-label="Choose your experience">
  <button class="vc-skip" type="button">Just browsing →</button>
  <div class="view-chooser__head"><span class="kicker">Welcome to The Athletic Clubs</span><h2>How are you visiting today?</h2></div>
  <div class="view-chooser__panels">
    <button class="vc-panel" type="button" data-choose="guest"><img src="{IMG}/indoor_tennis_court_group_1-1.jpg" alt="">
      <div class="vc-panel__body"><span class="vc-panel__kicker">First time here?</span><h3>I'm <span class="serif">checking it out</span></h3><p>Tour the clubs, see the sports and amenities, and grab a free trial.</p><span class="go">Show me around →</span></div></button>
    <button class="vc-panel" type="button" data-choose="member"><img src="{IMG}/woman_lifting_weights_little_rock_athletic_club.jpg" alt="">
      <div class="vc-panel__body"><span class="vc-panel__kicker">Welcome back</span><h3>I'm a <span class="serif">member</span></h3><p>Class schedules, club hours, reservations and your member tools.</p><span class="go">Take me in →</span></div></button>
  </div>
</div>
"""

member_strip = """
<div class="member-strip only-member"><div class="wrap">
  <span class="hello">Welcome back.</span>
  <a href="classes.html">Class Schedules</a>
  <a href="hours.html">Club Hours</a>
  <a href="tennis.html">Court Reservations</a>
  <a href="happenings.html">Happenings</a>
  <a href="therapy.html">Book Recovery</a>
</div></div>
"""

CORE_VALUES = [
    ("Fun", "The best way to be young and stay young is to keep playing and keep having fun. When you're in the club, we want to do everything in our power to make sure you're having fun, too. Play early. Play often. Play on."),
    ("Family", "We're just like your family, minus the arguments about who holds the remote. And since we're a family, we take seriously the chance to give you and the people you care about a place to get healthy, happy and just have fun."),
    ("Hospitality", "We're a little fanatical about it. Come in once, we'll know your face. Come in twice, we'll know your name. Come in three times, we'll know you back into your parking spot — and occasionally hum the theme from Rocky when you're on the treadmill."),
    ("Integrity", "Trust isn't freely given and can be quickly lost. That's why we do what we say we will, and nothing less. If we ever fall short, tell us — suggestion box, email, or just point and say “that guy.” We'll make it right."),
    ("Care", "Caring is in the DNA of our club — from leadership to staff to the members we serve. Genuinely good people gravitate here. When they do, we hire them, slap a name badge on them, and keep them around a long time."),
]

# ============================================================ CMS CONTENT
EVENTS = load_collection("events")
POSTS = load_collection("blog")


def blog_index_body():
    if not POSTS:
        cards = '<p class="body-copy">No posts yet — check back soon.</p>'
    else:
        cards = ""
        for i, p in enumerate(POSTS):
            num = f'<span class="card__num">{fmt_date(p.get("date"))} · {p.get("author","")}</span>'
            cards += (f'<a class="card" href="blog/{p["_slug"]}.html"><div class="card__media card__media--wide">'
                      f'<img src="{cms_img(p.get("image"))}" alt="{p.get("title","")}" loading="lazy">{num}'
                      f'<div class="card__label"><h3>{p.get("title","")}</h3></div></div>'
                      f'<div class="card__below"><p>{p.get("excerpt","")}</p></div></a>')
    return hero(
        "The Athletic Clubs Blog", ["Club news &amp;", '<span class="serif">stories</span>'],
        "Member spotlights, training tips, club news and a little behind-the-scenes fun — fresh from all three clubs.",
        img=f"{IMG}/community_little_rock_athletic.jpg", crumb="Blog",
        actions=[("Join the club", "join.html#trial", True)], page=True,
    ) + f"""
<section class="section"><div class="wrap">
  <div class="cards-head"><div><p class="eyebrow"><span class="num">01</span> Latest from the clubs</p><h2 class="h-display reveal" style="font-size:clamp(34px,4.6vw,72px)">On the <span class="serif">blog</span></h2></div></div>
  <div class="card-grid" data-stagger>{cards}</div>
</div></section>
""" + cta_band('Come be part of the <span class="serif">story</span>', "There's always something happening across our three clubs. Start with a free trial.", f"{IMG}/family_pool_athletic_club.jpg")


def blog_post_body(p):
    others = "".join(
        f'<a class="row-item" href="../blog/{o["_slug"]}.html"><span class="row-item__idx">→</span>'
        f'<span class="row-item__title">{o.get("title","")}</span>'
        f'<span class="row-item__desc">{o.get("excerpt","")}</span><span class="row-item__arrow">→</span></a>'
        for o in POSTS if o["_slug"] != p["_slug"])[:3] if len(POSTS) > 1 else ""
    more = f"""
<section class="section section--light"><div class="wrap">
  <div class="cards-head"><div><p class="eyebrow"><span class="num">02</span> Keep reading</p><h2 class="h-display reveal" style="font-size:clamp(30px,3.4vw,52px)">More from <span class="serif">the blog</span></h2></div>
  <a class="inline-link reveal" href="../blog.html">All posts →</a></div><div class="rows reveal">{others}</div>
</div></section>""" if others else ""
    return f"""
<section class="hero hero--page hero--post">
  <div class="hero__media"><img src="../{cms_img(p.get('image'))}" alt=""></div>
  <div class="hero__crumb"><div><a href="../index.html">Home</a> &nbsp;/&nbsp; <a href="../blog.html">Blog</a></div></div>
  <div class="hero__inner">
    <p class="hero__kicker">{fmt_date(p.get('date'))} &nbsp;·&nbsp; {p.get('author','The Athletic Clubs')}</p>
    <h1 class="hero__title"><span class="ln"><span style="transition-delay:.12s">{p.get('title','')}</span></span></h1>
  </div>
  <div class="hero__scroll" aria-hidden="true"></div>
</section>
<section class="section section--tight"><div class="wrap" style="max-width:760px">
  <div class="post-body reveal">{p['_body']}</div>
  <div class="reveal" style="margin-top:40px"><a class="btn btn--solid" href="../blog.html">← Back to the blog</a></div>
</div></section>
{more}
""" + cta_band('Where commitment meets <span class="serif">community</span>', "Like what you're reading? Come see it in person with a free trial.", f"../{IMG}/community_little_rock_athletic.jpg")


def page_sub(filename, title, desc, body):
    """Build a page that lives in a subfolder (blog/<slug>.html) — rewrite all paths up one level."""
    html = head(title, desc) + header_html("blog.html") + body + footer_html()
    # 1) root-absolute CMS paths (/join.html, /assets/..) → ../
    html = _re.sub(r'(href|src)="/(?!/)', r'\1="../', html)
    # 2) relative asset refs (assets/.. and assets/..?v=) → ../assets/..
    html = _re.sub(r'(href|src)="assets/', r'\1="../assets/', html)
    # 3) relative single-segment page links (tennis.html, index.html, blog.html) → ../
    html = _re.sub(r'(href)="([a-z0-9-]+\.html)(#[^"]*)?"', r'\1="../\2\3"', html)
    os.makedirs(os.path.join(OUT, "blog"), exist_ok=True)
    with open(os.path.join(OUT, filename), "w") as f:
        f.write(html)
    print("built", filename)


# ============================================================ HOME
home_body = view_chooser + hero(
    "Little Rock · Three Clubs, One Community",
    ["Find your", '<span class="serif">fit</span>'],
    "Tennis players who love yoga. Basketball players who swim. Lifters who swear by Pilates. Whatever your thing, you'll find it here — the most options, the best equipment, and the most knowledgeable staff in Central Arkansas.",
    video="assets/video/tac-hero.mp4",
    poster=f"{IMG}/tac-hero-poster.jpg",
    actions=[
        ("Start a Free Trial", "join.html#trial", True, "only-guest"),
        ("See the Possibilities", "clubs.html", False, "only-guest"),
        ("Class Schedule", "classes.html", True, "only-member"),
        ("Court Reservations", "tennis.html", False, "only-member"),
    ],
    meta=["Where commitment meets community", "3 Little Rock clubs", "One membership, endless options"],
) + member_strip + marquee(["Tennis", "Pickleball", "Aquatics", "Fitness", "Group Classes", "Basketball", "Racquetball", "Youth Camps", "Recovery"]) + f"""
<section class="section">
  <div class="wrap"><div class="intro-grid">
    <div><p class="eyebrow"><span class="num">01</span> Why we exist</p>
      <h2 class="h-display reveal">Fitness and fun are <span class="serif">soul mates</span></h2></div>
    <div class="intro-grid__right">
      <p class="lede reveal">Our members bear witness to the fact that exercise improves lives. We're a big, diverse family of tennis players, swimmers, runners, lifters, cannonballers, weekend warriors and kids who never grew up.</p>
      <p class="body-copy reveal">Whatever your preference, we're committed to providing the greatest number of options, the highest-quality equipment and the most knowledgeable staff in Central Arkansas. Fitness fades fast when interest wanes — so our goal is to keep you engaged and at the peak of your game.</p>
      <div class="reveal"><a class="inline-link" href="about.html">The Athletic Clubs story →</a></div>
    </div>
  </div></div>
</section>
""" + stats_band([
    (3, "", "Clubs across Little Rock"),
    (13, "", "Tennis courts (9 indoor, 4 out) at Athletic"),
    (6, "", "Swimming pools across the clubs"),
    (100, "+", "Group classes every week, included"),
]) + f"""
<section class="section">
  <div class="wrap"><div class="cards-head">
    <div><p class="eyebrow"><span class="num">02</span> Pick your play</p>
      <h2 class="h-display reveal" style="font-size:clamp(34px,4.6vw,72px)">Every way to <span class="serif">move</span></h2></div>
    <a class="inline-link reveal" href="clubs.html">Explore the clubs →</a></div>
    <div class="card-grid" data-stagger>
      <a class="card" href="tennis.html"><div class="card__media"><img src="{IMG}/indoor_tennis_court_group.jpg" alt="Tennis" loading="lazy"><span class="card__num">01</span><div class="card__label"><h3>Tennis</h3><span class="go">Explore →</span></div></div></a>
      <a class="card" href="pickleball.html"><div class="card__media"><img src="{IMG}/pickleballwebsite-12.jpg" alt="Pickleball" loading="lazy"><span class="card__num">02</span><div class="card__label"><h3>Pickleball</h3><span class="go">Explore →</span></div></div></a>
      <a class="card" href="fitness.html"><div class="card__media"><img src="{IMG}/bench_press_training_fitness.jpg" alt="Fitness" loading="lazy"><span class="card__num">03</span><div class="card__label"><h3>Fitness</h3><span class="go">Explore →</span></div></div></a>
      <a class="card" href="aquatics.html"><div class="card__media"><img src="{IMG}/happy_girl_splash_water.jpg" alt="Aquatics" loading="lazy"><span class="card__num">04</span><div class="card__label"><h3>Aquatics</h3><span class="go">Explore →</span></div></div></a>
      <a class="card" href="classes.html"><div class="card__media"><img src="{IMG}/yoga_pilates_ball_class.jpg" alt="Group classes" loading="lazy"><span class="card__num">05</span><div class="card__label"><h3>Group<br>Classes</h3><span class="go">Explore →</span></div></div></a>
      <a class="card" href="youth.html"><div class="card__media"><img src="{IMG}/kids_summer_camp_little_rock_athletic_club.jpg" alt="Youth" loading="lazy"><span class="card__num">06</span><div class="card__label"><h3>Youth &amp;<br>Camps</h3><span class="go">Explore →</span></div></div></a>
    </div>
  </div>
</section>
""" + marquee(["Little Rock Athletic Club", "Little Rock Racquet Club", "Downtown Athletic Club"], ghost=True) + split(
    "The flagship", "03", 'Little Rock <span class="serif">Athletic Club</span>',
    ["The king-daddy and queen-mama of Central Arkansas gyms. Two pools and a SprayGround, 13 tennis courts, three basketball courts, racquetball, a half-acre of cardio and weights, the RYDE spin studio, RazorFit, and a kids-only Down Under Center with a four-story adventure maze.",
     "Whatever sport, workout, activity or expertise you're after, LRAC has it — and everyone uses it differently. Make the club truly your own."],
    f"{IMG}/little_rock_athletic_club.jpg", "Little Rock Athletic Club", cta=("Explore LRAC", "lrac.html"), tag="Flagship"
) + split(
    "The neighborhood hangout", "04", 'Little Rock <span class="serif">Racquet Club</span>',
    ["Everyone just calls it “The Racquet Club.” Three idyllic outdoor pools (the parties are legendary), a sprawling spread of clay and hard tennis courts, indoor courts, a gym floor, Goldens poolside restaurant, and that easy-going Foxcroft vibe.",
     "Whether it's swimming, tennis, classes or just socializing, people are drawn here and effortlessly become part of the family."],
    f"{IMG}/little_rock_racquet_club_courts.jpg", "Little Rock Racquet Club", rev=True, cta=("Explore LRRC", "lrrc.html"), tag="Pools &amp; tennis"
) + split(
    "The workday gym", "05", 'Downtown <span class="serif">Athletic Club</span>',
    ["A small gym in a big office building downtown. Convenient if you're already there. Classes and showers available, a nice view of the river, excellent training staff — and time left to conquer the day."],
    f"{IMG}/img_2114.jpg", "Downtown Athletic Club", cta=("Explore Downtown", "downtown.html"), tag="On the river"
) + f"""
<section class="section section--light">
  <div class="wrap"><div class="cards-head">
    <div><p class="eyebrow"><span class="num">06</span> Always something happening</p>
      <h2 class="h-display reveal" style="font-size:clamp(34px,4.6vw,72px)">This season at <span class="serif">the clubs</span></h2></div>
    <a class="inline-link reveal" href="happenings.html">View all happenings →</a></div>
    <div class="card-grid" data-stagger>
      {''.join(f'<a class="card" href="{cms_link(e.get("link","happenings.html"))}"><div class="card__media card__media--wide"><img src="{cms_img(e.get("image"))}" alt="{e.get("title","")}" loading="lazy"><div class="card__label"><h3>{e.get("title","")}</h3></div></div><div class="card__below"><p>{e.get("_body","")[3:-4][:130]}</p></div></a>' for e in EVENTS[:3])}
    </div>
  </div>
</section>
""" + cta_band(
    'Where commitment meets <span class="serif">community</span>',
    "Come see why our members never want to leave. Start with a free trial, tour any of our three clubs, and find your fit.",
    f"{IMG}/community_little_rock_athletic.jpg"
)

# ============================================================ ABOUT
about_body = hero(
    "About The Athletic Clubs", ["Play", '<span class="serif">on</span>'],
    "We love to run, jump, serve, swim, splash, sweat, lap, lunge, squat, compete and do pretty much anything associated with fitness. We believe fitness and fun aren't just compatible — they're soul mates that should never be apart. It's why this club exists.",
    img=f"{IMG}/community_little_rock_athletic.jpg", crumb="About",
    actions=[("Talk to us", "#contact", True), ("Our three clubs", "clubs.html", False)], page=True,
) + f"""
<section class="section section--tight"><div class="wrap"><div class="intro-grid">
  <div><p class="eyebrow"><span class="num">01</span> Who we are</p><h2 class="h-display reveal">A big, diverse <span class="serif">family</span></h2></div>
  <div class="intro-grid__right">
    <p class="lede reveal">Tennis players, swimmers, runners, lifters, cannonballers, stairmaster-ers, weekend warriors, big kids, little kids and kids who never grew up.</p>
    <p class="body-copy reveal">More than ever, we're committed to helping you — our members — play often, play hard and Play On. With extensive facilities, a substantial staff and a deep range of amenities, it would be easy to lose sight of our purpose. Fortunately, we've boiled it down to five principles that drive us and inform every decision we make.</p>
  </div>
</div></div></section>
""" + marquee(["Fun", "Family", "Hospitality", "Integrity", "Care"], accent=True) + f"""
<section class="section"><div class="wrap">
  <div class="cards-head"><div><p class="eyebrow"><span class="num">02</span> Core values</p><h2 class="h-display reveal" style="font-size:clamp(34px,4.6vw,72px)">What drives <span class="serif">us</span></h2></div></div>
  <div class="pillars" data-stagger>{''.join(f'<div class="pillar"><span class="pillar__num">{i:02d}</span><h3>{n}</h3><p>{d}</p></div>' for i,(n,d) in enumerate(CORE_VALUES,1))}</div>
</div></section>
""" + form_section(
    "contact", "03", "We're listening",
    'Your say in how we do <span class="serif">business</span>',
    "Our members have a say in how we run the clubs. Your ideas, insights and good old-fashioned complaints tell us where, how and when to improve. Give us a call, an email, or talk to us face to face — either way, we're listening.",
    "Send It Over",
) + cta_band('Come <span class="serif">play</span> with us', "Three clubs, one community, and a free trial with your name on it.", f"{IMG}/family_pool_athletic_club.jpg")

# ============================================================ CLUBS
clubs_body = hero(
    "Our Clubs", ["Three clubs.", 'One <span class="serif">community</span>.'],
    "Little Rock Athletic Club, Little Rock Racquet Club, and the Downtown Athletic Club. Each has its own personality — and an All-Access membership opens all three.",
    img=f"{IMG}/little_rock_athletic_club.jpg", crumb="Clubs",
    actions=[("Join Now", "join.html", True)], page=True,
) + split(
    "Flagship", "01", 'Little Rock <span class="serif">Athletic Club</span>',
    ["The place with it all — tennis, pickleball, racquetball, basketball, two pools and a SprayGround, a half-acre of cardio and weights, the RYDE spin studio, RazorFit, dozens of weekly classes, the kids' Down Under Center, Blue Court Grill and more."],
    f"{IMG}/little_rock_athletic_club.jpg", "LRAC", cta=("Explore LRAC", "lrac.html"), tag="The flagship"
) + split(
    "Pools &amp; tennis", "02", 'Little Rock <span class="serif">Racquet Club</span>',
    ["The neighborhood hangout in Foxcroft. Three outdoor pools, a 50-meter and 25-yard lap pool, clay and hard tennis courts, indoor courts, a gym floor, FoxFit, Goldens poolside restaurant, and pool parties that are genuinely legendary."],
    f"{IMG}/little_rock_racquet_club_courts.jpg", "LRRC", rev=True, cta=("Explore LRRC", "lrrc.html"), tag="The hangout"
) + split(
    "On the river", "03", 'Downtown <span class="serif">Athletic Club</span>',
    ["A small gym in a big office building downtown. Convenient, with classes and showers, a nice view of the river, and excellent training staff. Conquer your workout and still have time to conquer the day."],
    f"{IMG}/img_2117.jpg", "Downtown", cta=("Explore Downtown", "downtown.html"), tag="The workday gym"
) + f"""
<section class="section section--light"><div class="wrap"><div class="intro-grid">
  <div><p class="eyebrow"><span class="num">04</span> One membership, all three</p><h2 class="h-display reveal">Go <span class="serif">All-Access</span></h2></div>
  <div class="intro-grid__right">
    <p class="lede reveal">All-Access membership gives you the run of our entire family of clubs — the Little Rock Athletic Club, the Little Rock Racquet Club and the Downtown Athletic Club.</p>
    <p class="body-copy reveal">Join now and get $100 worth of guest passes — and no contract, ever. Tiers for every stage of life, from young individual to senior family, with kids under 25 added for just $17/month each.</p>
    <div class="reveal"><a class="inline-link" href="join.html">See all membership options →</a></div>
  </div>
</div></div></section>
""" + cta_band('One membership. <span class="serif">Endless options.</span>', "Find the club — or clubs — that fit your life. No contract required.", f"{IMG}/community_little_rock_athletic.jpg")


# ============================================================ TENNIS
tennis_body = hero(
    "Tennis", ["Net a healthy body and", 'hearty <span class="serif">competition</span>'],
    "We didn't invent tennis in Little Rock, but sometimes it feels that way. We introduced the city's first indoor courts years ago and haven't relinquished the pursuit of the best environment for the sport since. Today: indoor, outdoor and clay play for leagues, lessons, USTA teams, juniors and more.",
    img=f"{IMG}/indoor_tennis_court_group.jpg", crumb="Tennis",
    actions=[("Book a Lesson", "join.html#trial", True), ("Our courts", "#courts", False)],
    meta=["13 courts at Athletic", "Clay &amp; hard at Racquet", "Best pros in town"], page=True,
) + split(
    "Adult Learn to Play", "01", 'Eight weeks to your <span class="serif">first rally</span>',
    ["Picture this: eight weeks from now, you're rallying consistently and loving every minute. That's exactly what Adult Learn to Play delivers — a proven ball progression that gets you in the game faster, with more confidence and measurably more fun.",
     "Whether you've never held a racquet or you're knocking the rust off, our pros meet you where you are."],
    f"{IMG}/tennis_lessons_little_rock_athletic_club.jpg", "Tennis lessons", cta=("Ask about the next session", "join.html#trial"), tag="Beginners welcome"
) + f"""
<section class="section section--light" id="courts"><div class="wrap">
  <div class="cards-head"><div><p class="eyebrow"><span class="num">02</span> Lessons, leagues &amp; play</p><h2 class="h-display reveal" style="font-size:clamp(34px,4.6vw,72px)">Your game, <span class="serif">leveled up</span></h2></div></div>
  <div class="rows reveal">
    <div class="row-item"><span class="row-item__idx">01</span><span class="row-item__title">Private &amp; Group Lessons</span><span class="row-item__desc">We employ the best tennis pros in town, available for individual or group instruction at every level.</span><span class="row-item__arrow">→</span></div>
    <div class="row-item"><span class="row-item__idx">02</span><span class="row-item__title">Leagues</span><span class="row-item__desc">Active teams playing with sportsmanship across varying levels — singles, doubles, mixed. Everyone has fun.</span><span class="row-item__arrow">→</span></div>
    <div class="row-item"><span class="row-item__idx">03</span><span class="row-item__title">Clinics &amp; Live Ball</span><span class="row-item__desc">High-energy group sessions to sharpen your strokes, footwork and match play.</span><span class="row-item__arrow">→</span></div>
    <div class="row-item"><span class="row-item__idx">04</span><span class="row-item__title">USTA &amp; Tournaments</span><span class="row-item__desc">A club championship every January, plus junior and adult tournaments throughout the year.</span><span class="row-item__arrow">→</span></div>
    <div class="row-item"><span class="row-item__idx">05</span><span class="row-item__title">Junior &amp; Kids' Academy</span><span class="row-item__desc">From first swings to competitive juniors, our academy builds skills, confidence and a love of the game.</span><span class="row-item__arrow">→</span></div>
  </div>
</div></section>
""" + cta_band('Those little green balls won\'t hit <span class="serif">themselves</span>', "Book a lesson, join a league, or just reserve a court for a pick-up game. Your tennis game is sure to improve here.", f"{IMG}/r4a8153.jpg")

# ============================================================ PICKLEBALL
pickleball_body = hero(
    "Pickleball", ["Pickleball with a", '<span class="serif">club vibe</span>'],
    "Pickleball at the Athletic Club isn't just a sport — it's a scene. Our courts stay lively with friendly faces, upbeat games and a community that knows how to create fun. Beginners feel welcome, seasoned players find great competition, and everyone enjoys the easy camaraderie.",
    img=f"{IMG}/pickleballwebsite-12.jpg", crumb="Pickleball",
    actions=[("Try Pickleball", "join.html#trial", True), ("Ways to play", "#play", False)],
    meta=["Open play &amp; leagues", "Clinics &amp; private lessons", "Tournaments &amp; mixers"], page=True,
) + f"""
<section class="section"><div class="wrap"><div class="intro-grid">
  <div><p class="eyebrow"><span class="num">01</span> Pickleball, the Club way</p><h2 class="h-display reveal">Your best pickleball days <span class="serif">start here</span></h2></div>
  <div class="intro-grid__right">
    <p class="lede reveal">We offer open play, round robins, leagues, clinics, private instruction, court reservations and tournaments — plenty of ways to learn, play, compete and have fun.</p>
    <p class="body-copy reveal">And here's the bonus: your pickleball comes with the entire Club experience. Beautiful fitness areas, dedicated recovery and spa amenities, energizing classes, food and beverage, and welcoming places to unwind. It's pickleball wrapped in everything that makes Club life special.</p>
  </div>
</div></div></section>
""" + split(
    "Ways to play", "02", 'Open play to <span class="serif">tournaments</span>',
    ["Whether you're picking up a paddle for the first time or chasing the next banner, there's a session for you. Monthly themed mixers and special events keep the community buzzing, and our pros are ready when you want to level up."],
    f"{IMG}/aa_rettpeek_athleticclub_240227_2957a.jpg", "Pickleball at the Club", rev=True, tag="All levels"
) + f"""
<section class="section section--light" id="play"><div class="wrap"><div class="rows reveal">
  <div class="row-item"><span class="row-item__idx">01</span><span class="row-item__title">Open Play &amp; Round Robins</span><span class="row-item__desc">Drop in, rotate partners, and meet the community. Friendly, upbeat, always welcoming.</span><span class="row-item__arrow">→</span></div>
  <div class="row-item"><span class="row-item__idx">02</span><span class="row-item__title">Leagues</span><span class="row-item__desc">Organized play with sportsmanship and just enough competition to keep it spicy.</span><span class="row-item__arrow">→</span></div>
  <div class="row-item"><span class="row-item__idx">03</span><span class="row-item__title">Lessons, Clinics &amp; Intro</span><span class="row-item__desc">Private instruction, progression classes and beginner intros to get you rallying fast.</span><span class="row-item__arrow">→</span></div>
  <div class="row-item"><span class="row-item__idx">04</span><span class="row-item__title">Tournaments &amp; Special Events</span><span class="row-item__desc">From Best of the Best to junior camps and themed mixers — the calendar stays full.</span><span class="row-item__arrow">→</span></div>
</div></div></section>
""" + cta_band('At the Club, pickleball <span class="serif">thrives</span>', "Because our members do. Join our community, discover all the ways to play, and enjoy everything the Club offers.", f"{IMG}/milp-1.jpg")

# ============================================================ RACQUETBALL
racquetball_body = hero(
    "Racquetball", ["Establish court", '<span class="serif">dominance</span>'],
    "Racquetball combines cardio, agility, endurance and mental fortitude for a fun game and a full-body workout. It's all about strategy and establishing court dominance — and the average game takes about 45 minutes, which is exactly why you'll see matches at lunch.",
    img=f"{IMG}/indoor_courts_1.jpg", crumb="Racquetball",
    actions=[("Reserve a Court", "join.html#trial", True)],
    meta=["Two glass-enclosed courts", "Complimentary for members", "Reserve a day ahead"], page=True,
) + split(
    "It's on the house", "01", 'Racquetball is <span class="serif">complimentary</span>',
    ["Members of the Athletic Club can reserve one of our two glass-enclosed racquetball courts one day in advance — on the app or by contacting the Front Desk — free of charge. Yep, that's right. Racquetball is complimentary at the Club.",
     "Bring a friend, bring your competitive streak, and squeeze a full-body workout into your lunch hour."],
    f"{IMG}/men_playing_basketball.jpg", "Courts at the Club", tag="Members free"
) + cta_band('Strategy, sweat and <span class="serif">a little chaos</span>', "Reserve a glass court and find out why racquetball regulars are so hard to beat.", f"{IMG}/tennis_shoes_indoor_court.jpg")

# ============================================================ BASKETBALL
basketball_body = hero(
    "Basketball", ["Six goals.", 'Your <span class="serif">game</span>.'],
    "Up for a full-court game or a shoot-around with the kids? We've got you covered with six goals at the Athletic Club and trainers ready to fine-tune your game. Summer basketball camp is registering now.",
    img=f"{IMG}/men_playing_basketball.jpg", crumb="Basketball",
    actions=[("Basketball Academy", "join.html#trial", True), ("Gym schedule", "#schedule", False)],
    meta=["Three courts at Athletic", "One court just for kids", "Academy for all ages"], page=True,
) + split(
    "Basketball Academy", "01", 'Master the <span class="serif">basics</span>',
    ["We believe mastery of certain basic skills is critical for the future success of your player. The goal is to learn proper technique and ingrain it so it can be counted on under pressure.",
     "Our knowledgeable coaches work with individuals, small groups and teams to do exactly that — building fundamentals, confidence and a love of the game."],
    f"{IMG}/basketball_training_shooting_hoop.jpg", "Basketball Academy", rev=True, cta=("Register for camp", "join.html#trial"), tag="All ages"
) + f"""
<section class="section section--light" id="schedule"><div class="wrap"><div class="intro-grid">
  <div><p class="eyebrow"><span class="num">02</span> Gym floor schedule</p><h2 class="h-display reveal">Run the <span class="serif">floor</span></h2></div>
  <div class="intro-grid__right"><p class="lede reveal">Full-court games, pick-up runs and family shoot-arounds — six goals available at Athletic with court availability posted on the gym floor schedule. Trainers are on hand to fine-tune your game whenever you want to work.</p>
  <div class="reveal"><a class="inline-link" href="hours.html">See club hours →</a></div></div>
</div></div></section>
""" + cta_band('Bring your <span class="serif">A-game</span>', "Join the Academy, run pick-up, or sign the kids up for camp. The court's waiting.", f"{IMG}/r4a0343.jpg")

# ============================================================ AQUATICS
aquatics_body = hero(
    "Aquatics", ["The water's", '<span class="serif">fine</span>'],
    "Early-morning laps with just you and your thoughts, or all-out battle with rogue toddlers armed with the latest water-gun technology? Great — our pools handle every aquatic pursuit, from leisurely cannonballs to intense team competition.",
    img=f"{IMG}/backstroke_lap_pool_little_rock.jpg", crumb="Aquatics",
    actions=[("Swim Lessons", "join.html#trial", True), ("Programs", "#programs", False)],
    meta=["6 pools across the clubs", "Year-round indoor swim", "Top-ranked Dolphins team"], page=True,
) + f"""
<section class="section"><div class="wrap"><div class="cards-head">
  <div><p class="eyebrow"><span class="num">01</span> Year-round programs</p><h2 class="h-display reveal" style="font-size:clamp(34px,4.6vw,72px)">Made for every <span class="serif">swimmer</span></h2></div>
  <a class="inline-link reveal" href="join.html#trial">Get in the water →</a></div>
  <div class="card-grid" data-stagger>
    <div class="card"><div class="card__media"><img src="{IMG}/swim_lessons_pink_cap.jpg" alt="Swim lessons" loading="lazy"><div class="card__label"><h3>Swim Lessons</h3></div></div><div class="card__below"><p>From toddlers blowing their first bubbles to budding competitive swimmers honing strokes — private, semi-private and group lessons from six months old and up.</p></div></div>
    <div class="card"><div class="card__media"><img src="{IMG}/copy_of_arkansas_dolphins_swim_team.png" alt="Swim team" loading="lazy"><div class="card__label"><h3>Arkansas Dolphins</h3></div></div><div class="card__below"><p>Our swim team has a rich history of excellence and a strong positive influence in the community — consistently top-ranked in the state.</p></div></div>
    <div class="card"><div class="card__media"><img src="{IMG}/freestyle_swimming_pool_1.jpg" alt="Masters swim" loading="lazy"><div class="card__label"><h3>Masters Swim</h3></div></div><div class="card__below"><p>For adults serious about improving their swimming. Challenging, rewarding, and a genuinely great group.</p></div></div>
    <div class="card"><div class="card__media"><img src="{IMG}/indoor_pool_fitness_class.jpg" alt="AquaFit" loading="lazy"><div class="card__label"><h3>AquaFit</h3></div></div><div class="card__below"><p>Low-impact, high-energy water workouts that are easy on the joints and tough on the calories.</p></div></div>
    <div class="card"><div class="card__media"><img src="{IMG}/woman_rowing_outdoor_water.jpg" alt="Rowing" loading="lazy"><div class="card__label"><h3>Rowing</h3></div></div><div class="card__below"><p>Members 12+ can learn to row on the Little Maumelle and Arkansas rivers through our partnership with Rock City Rowing.</p></div></div>
    <div class="card"><div class="card__media"><img src="{IMG}/diving_board_flip_fun.jpg" alt="Open swim" loading="lazy"><div class="card__label"><h3>Open Swim &amp; Play</h3></div></div><div class="card__below"><p>Lap swim, family splash time, the SprayGround, slides and diving boards — come for laps at dawn or a day of play in the sun.</p></div></div>
  </div>
</div></section>
""" + split(
    "Swim all year", "02", 'Rain, shine or <span class="serif">snow</span>',
    ["In the colder months, the glass walls go up around the 25-yard lap pool and the inflatable bubble roof goes on — so we offer indoor swimming all fall, winter and spring until the weather warms again.",
     "Come for laps at dawn, a day of play in the sun, or a calm evening swim. The water's always fine."],
    f"{IMG}/swim_water_little_rock_athletic_club.jpg", "Pools at the clubs", rev=True, tag="Year-round", light=True
) + cta_band('Cannonball <span class="serif">in</span>', "Sign up for lessons, join the Masters group, or just come splash. Everyone's welcome in the water.", f"{IMG}/happy_girl_splash_water.jpg")


# ============================================================ FITNESS
fitness_body = hero(
    "Fitness", ["Fitness is", '<span class="serif">personal</span>'],
    "Break 1:30 on the 100m freestyle. Crack 225 on the bench. Or just reclaim your waist size and wardrobe from a few years ago. Fitness is subjective — which is why we offer a huge range of equipment, programs and instruction to help you reach your goals.",
    img=f"{IMG}/bench_press_training_fitness.jpg", crumb="Fitness",
    actions=[("Free Strategy Session", "join.html#trial", True), ("Explore programs", "#programs", False)],
    meta=["Half-acre of cardio &amp; weights", "Free member strategy sessions", "RazorFit, RYDE &amp; more"], page=True,
) + split(
    "Not sure where to start?", "01", 'Free member <span class="serif">strategy sessions</span>',
    ["What does fitness mean to you? Whatever the answer, you don't have to figure it out alone. We offer free member strategy sessions for exactly this purpose — a no-pressure sit-down to map your goals and the fastest, most enjoyable path to them.",
     "From there, our trainers, classes and equipment do the rest."],
    f"{IMG}/personal_trainer_smiling_little_rock_athetic_club.jpg", "Strategy session", cta=("Book a strategy session", "join.html#trial"), tag="Included"
) + f"""
<section class="section section--light" id="programs"><div class="wrap">
  <div class="cards-head"><div><p class="eyebrow"><span class="num">02</span> Signature programs</p><h2 class="h-display reveal" style="font-size:clamp(34px,4.6vw,72px)">Train your <span class="serif">way</span></h2></div></div>
  <div class="card-grid" data-stagger>
    <a class="card" href="personal-training.html"><div class="card__media"><img src="{IMG}/personal_training_weight_lifting.jpg" alt="Personal training" loading="lazy"><div class="card__label"><h3>Personal Training</h3><span class="go">Explore →</span></div></div></a>
    <div class="card"><div class="card__media"><img src="{IMG}/best_level_digital_happenings_thumb.png" alt="Best Level" loading="lazy"><div class="card__label"><h3>Best Level</h3></div></div><div class="card__below"><p>At our Athletic location, Best Level is built for women 45+. Around the research of Dr. Stacy Sims, it combines hormone-aware strength training, recovery, nutrition and science-backed programming to help you train smarter and feel better.</p></div></div>
    <div class="card"><div class="card__media"><img src="{IMG}/cross_fit_little_rock.jpg" alt="RazorFit" loading="lazy"><div class="card__label"><h3>RazorFit</h3></div></div><div class="card__below"><p>Highly popular RazorFit (formerly Razorback CrossFit) classes morning, afternoon and evening daily — fully included. The community supports, competes and keeps each other accountable on the Workout of the Day.</p></div></div>
    <a class="card" href="classes.html"><div class="card__media"><img src="{IMG}/cycling_group_class_exercise.jpg" alt="RYDE" loading="lazy"><div class="card__label"><h3>RYDE Studio</h3><span class="go">Explore →</span></div></div></a>
  </div>
</div></section>
""" + split(
    "Acres of cardio &amp; weights", "03", 'Busy, but <span class="serif">never crowded</span>',
    ["Sweat out some stress in our 12-screen cardio theater or find your favorite machines across four different workout floors. We order only the best, top-grade cardio, weights and strength equipment to fill our half-acre workout space.",
     "We even have a much-used indoor track for walking and running in any weather, plus Peloton and Keiser bikes for your private interactive workouts."],
    f"{IMG}/cardio_weights_north_little_rock.jpg", "Cardio and weights", rev=True, cta=("See amenities", "cardio-weights.html"), tag="½ acre"
) + cta_band('Your goals. Our <span class="serif">playground</span>.', "Start with a free strategy session and a trial. We'll help you find your fit.", f"{IMG}/img_9587.jpg")

# ============================================================ PERSONAL TRAINING
pt_body = hero(
    "Personal Training", ["A plan built", 'around <span class="serif">you</span>'],
    "Our certified personal trainers customize a training program for you — whatever your athletic skill, fitness level, age or goal. One-on-one attention, real accountability, and a plan that actually fits your life.",
    img=f"{IMG}/personal_training_shoulder_taps_2.jpg", crumb='<a href="fitness.html">Fitness</a> &nbsp;/&nbsp; Personal Training',
    actions=[("Book a Free Consult", "join.html#trial", True)],
    meta=["Certified trainers", "Every level &amp; goal", "Free strategy session to start"], page=True,
) + split(
    "Where to begin", "01", 'Start with a free <span class="serif">strategy session</span>',
    ["Not sure what you need? Every member gets a complimentary strategy session — we'll assess where you are, where you want to go, and the smartest way to get there.",
     "From there, your trainer designs a program around your goals, keeps you accountable, and adjusts as you grow stronger."],
    f"{IMG}/personal_training_weight_lifting.jpg", "Personal training", cta=("Book your session", "join.html#trial"), tag="Included"
) + cta_band('Stronger starts with a <span class="serif">plan</span>', "Tell us your goal and we'll pair you with the trainer who's right for you.", f"{IMG}/bench_press_training_fitness.jpg")

# ============================================================ CLASSES
classes_body = hero(
    "Group Classes", ["Yours for the", '<span class="serif">taking</span>'],
    "If a group exercise pursuit has been invented, chances are we have a class for it — and they're all included in your membership. Dozens every week, with no limit to how many you can take (well, your muscles might have a limit, but we don't).",
    img=f"{IMG}/yoga_pilates_ball_class.jpg", crumb="Classes",
    actions=[("See the Schedule", "join.html#trial", True), ("Class types", "#types", False)],
    meta=["100+ classes weekly", "All included", "Every level welcome"], page=True,
) + f"""
<section class="section"><div class="wrap"><div class="intro-grid">
  <div><p class="eyebrow"><span class="num">01</span> No shaming, ever</p><h2 class="h-display reveal">Welcoming for <span class="serif">every body</span></h2></div>
  <div class="intro-grid__right">
    <p class="lede reveal">We hire the best instructors in Little Rock and encourage them to create welcoming, fully supportive class environments for people of every shape, size and fitness level.</p>
    <p class="body-copy reveal">We don't allow body shaming — or any kind of shaming at all. We're all here for our health, entertainment and personal reasons. Being here means you're accepted and welcome. Period. Some classes require registration; Club-specific schedules are posted online.</p>
  </div>
</div></div></section>
""" + f"""
<section class="section section--flush"><div class="gallery wrap">
  <div class="g-item g-item--a reveal-img"><img src="{IMG}/cycling_group_class_exercise.jpg" alt="Cycling class" loading="lazy"></div>
  <div class="g-item g-item--b reveal-img"><img src="{IMG}/28_pilatesreform.jpg" alt="Reformer Pilates" loading="lazy"></div>
  <div class="g-item g-item--c reveal-img"><img src="{IMG}/group_fitness_class_weights.jpg" alt="Group fitness" loading="lazy"></div>
</div></section>
""" + f"""
<section class="section" id="types"><div class="wrap">
  <div class="cards-head"><div><p class="eyebrow"><span class="num">02</span> A class for everything</p><h2 class="h-display reveal" style="font-size:clamp(34px,4.6vw,72px)">Find your <span class="serif">favorite</span></h2></div></div>
  {accordion([
    ("Yoga", "Decades of combined teaching experience across Vinyasa Flow, Yin Yoga, Hot Yoga, Yoga Foundations, Yoga Stretch, PiYo and more. Amazing teachers and human beings."),
    ("Strength &amp; Conditioning", "Barre, Cardio Barre, Sculpt, SH1FT, L1FT, Total Body Conditioning, Burn30, Foundation Training, BeachBody, Power Push — and yes, even a Jump Roping class."),
    ("RazorFit", "Our wildly popular CrossFit-style community trains morning, afternoon and evening daily. Support, compete and stay accountable on the Workout of the Day. Fully included."),
    ("RYDE Cycling", "A top-of-the-line dedicated spin studio with daily classes from Rhythm Ryde to Performance Cycling — laser lights, empowering tunes, and rides through the hills of rural France on screen."),
    ("Reformer Pilates", "Strengthen, lengthen and improve posture and control on the reformer, guided by expert instructors. Registration may be required."),
    ("Dance &amp; Cardio", "Hip Hop Cardio Dance and more — get a workout in without it ever feeling like one."),
  ])}
</div></section>
""" + cta_band('They\'re all <span class="serif">included</span>', "Come as often as you want — there's no cap. Find a class, find your people, and Play On.", f"{IMG}/box_jump_group_exercise.jpg")

# ============================================================ THERAPY
therapy_body = hero(
    "Therapy &amp; Massage", ["Do better.", 'Feel <span class="serif">better</span>.'],
    "Our physical therapists are here to make sure you function at your fullest potential — to help you do better, feel better and heal better. As concierge providers, they build customized care plans without needing a physician's referral.",
    img=f"{IMG}/physical_therapy_arm_body.jpg", crumb="Therapy",
    actions=[("Book a Session", "about.html#contact", True)],
    meta=["No referral needed", "Private-pay concierge care", "Massage off the locker rooms"], page=True,
) + split(
    "Physical therapy", "01", 'Care on <span class="serif">your terms</span>',
    ["You're not committed to anything — ever. Frequency and type of care are completely at your discretion. The only thing you have to do is ask for help, and our highly experienced team takes it from there.",
     "Appointments are available at Athletic and Racquet. Our clinics are private-pay, but we can complete a PT “super bill” you can file with your insurer for reimbursement. Members may charge services to their Club accounts."],
    f"{IMG}/physical_therapy_goniometer_knee.jpg", "Physical therapy", cta=("Meet the therapists", "about.html#contact"), tag="Concierge"
) + split(
    "Massage therapy", "02", 'Recovery that feels <span class="serif">earned</span>',
    ["Our wonderful massage therapists give therapeutic massages conveniently right off the locker rooms. Whether you're working out a tennis-match knot or just unwinding, it's the perfect bookend to your time at the Club."],
    f"{IMG}/copy_of_head_massage_little_rock_athletic_club.jpg", "Massage therapy", rev=True, tag="Off the locker rooms", light=True
) + cta_band('Your body has earned <span class="serif">this</span>', "Book physical therapy or a massage and walk out feeling like a new person.", f"{IMG}/physical_therapy_recovery_arm_1.jpg")

# ============================================================ YOUTH
youth_body = hero(
    "Youth", ["Flip Saturday afternoon", 'on its <span class="serif">ear</span>'],
    "Balancing fitness and family is a challenge — so we built our clubs as sanctuaries where parents and kids can both get healthy. Tons of stuff lets your kids burn off energy and go bananas (safely, of course) while you work out in kid-free bliss.",
    img=f"{IMG}/kids_summer_camp_little_rock_athletic_club.jpg", crumb="Youth",
    actions=[("Camps &amp; Programs", "happenings.html", True), ("Day care", "day-care.html", False)],
    meta=["Camps year-round", "State-licensed after-school care", "Nursery to college"], page=True,
) + f"""
<section class="section"><div class="wrap"><div class="cards-head">
  <div><p class="eyebrow"><span class="num">01</span> A family affair</p><h2 class="h-display reveal" style="font-size:clamp(34px,4.6vw,72px)">Made for the <span class="serif">whole crew</span></h2></div></div>
  <div class="card-grid" data-stagger>
    <div class="card"><div class="card__media"><img src="{IMG}/girls_laughing_fun_camp_1.jpg" alt="Camp" loading="lazy"><div class="card__label"><h3>Camps</h3></div></div><div class="card__below"><p>Spring break, summer and holiday camps at Athletic and Racquet — sports, arts and outdoor exploration where kids learn new skills and make new friends.</p></div></div>
    <div class="card"><div class="card__media"><img src="{IMG}/after_school_care_athletic.jpg" alt="After school care" loading="lazy"><div class="card__label"><h3>After School Care</h3></div></div><div class="card__below"><p>Our state-licensed program for grades K–6 is designed to exercise the mind and body of your child. Currently offered at our Athletic club.</p></div></div>
    <div class="card"><div class="card__media"><img src="{IMG}/basketball_training_shooting_hoop.jpg" alt="Youth sports" loading="lazy"><div class="card__label"><h3>Sports Academies</h3></div></div><div class="card__below"><p>From elementary onward, kids can learn a sport in our Tennis, Swimming and Basketball academies — or join the top-ranked Arkansas Dolphins swim team.</p></div></div>
    <div class="card"><div class="card__media"><img src="{IMG}/tumble_play_balance_beam.jpg" alt="LEAP" loading="lazy"><div class="card__label"><h3>LEAP Activity Room</h3></div></div><div class="card__below"><p>An exciting activity space for the little ones to tumble, balance, climb and play.</p></div></div>
    <div class="card"><div class="card__media"><img src="{IMG}/jungle_gym_girl_excited.jpg" alt="Down Under Center" loading="lazy"><div class="card__label"><h3>Down Under Center</h3></div></div><div class="card__below"><p>A kids-only zone with a basketball court, craft rooms and a four-story adventure maze that makes kids' eyes go wide.</p></div></div>
    <div class="card"><div class="card__media"><img src="{IMG}/girl_birthday_party_little_rock_athletic_club.jpg" alt="Birthday parties" loading="lazy"><div class="card__label"><h3>Birthday Parties</h3></div></div><div class="card__below"><p>Best-of-Little-Rock-winning party facilities — bring your own cake and have a fabulous pool party or wear them out in the Down Under Center.</p></div></div>
  </div>
</div></section>
""" + cta_band('Where kids actually want to <span class="serif">go</span>', "Day camps, after-school care, academies and a four-story maze. Your workout — and their best day — start here.", f"{IMG}/kids_fun_little_rock_athletic_club.jpg")


# ============================================================ CLUB DETAIL PAGES
lrac_body = hero(
    "Little Rock Athletic Club", ["The place", 'with <span class="serif">it all</span>'],
    "The king-daddy and queen-mama of Central Arkansas gyms, and the flagship of The Athletic Clubs. Whatever sport, workout, equipment, activity or expertise you're looking for, LRAC has it — and everyone uses it differently. That's what makes it special.",
    img=f"{IMG}/little_rock_athletic_club.jpg", crumb='<a href="clubs.html">Clubs</a> &nbsp;/&nbsp; LRAC',
    actions=[("Join LRAC", "join.html", True), ("Club hours", "hours.html", False)],
    meta=["13 tennis courts", "2 pools + SprayGround", "½ acre of cardio &amp; weights"], page=True,
) + split(
    "Happy kiddos", "01", 'Built for the whole <span class="serif">family</span>',
    ["Two swimming pools (a 25-yard lap pool plus a recreational pool) and a SprayGround, a kids-only Down Under Center with a basketball court, party rooms and a four-story adventure maze. Private, semi-private and group swim lessons from six months old and up.",
     "Amazing after-school care, Kids' Nights Out, day camps, sports academies, the Arkansas Dolphins swim team, teen fitness classes, and certified day-care staff who love your littlest ones. We have members who were once in the nursery now bringing their own babies."],
    f"{IMG}/jungle_gym_girl_excited.jpg", "Down Under Center", cta=("Youth programs", "youth.html"), tag="Nursery to college"
) + split(
    "Going courting", "02", 'Courts for <span class="serif">days</span>',
    ["Where else in Little Rock can you find two racquetball courts, three basketball courts (one just for kids), 13 tennis courts (9 indoor, 4 outdoor), pickleball at designated times, and an outdoor volleyball court?",
     "We employ the best tennis pros in town for private or group instruction, run active leagues, host a club championship every January, and welcome you to try any of it. Join a league or just reserve a court for a pick-up game."],
    f"{IMG}/indoor_tennis_court_group.jpg", "Tennis at LRAC", rev=True, cta=("Explore tennis", "tennis.html"), tag="13 courts"
) + split(
    "Acres of cardio &amp; weights", "03", 'Busy, never <span class="serif">crowded</span>',
    ["Sweat out stress in our 12-screen cardio theater or find your favorite machines across four workout floors. Top-grade cardio, weights and strength equipment fill our half-acre workout space, plus an indoor track for any weather.",
     "Spin the hits in our dedicated RYDE Studio, train daily with RazorFit, and choose from dozens of weekly group classes — all included."],
    f"{IMG}/cardio_weights_north_little_rock.jpg", "Cardio and weights", cta=("See the amenities", "amenities.html"), tag="½ acre"
) + cta_band('Make the club <span class="serif">your own</span>', "So many choices, you can do it your way. Start with a free trial at the flagship.", f"{IMG}/community_little_rock_athletic.jpg")

lrrc_body = hero(
    "Little Rock Racquet Club", ["The neighborhood", '<span class="serif">hangout</span>'],
    "Everyone just calls it “The Racquet Club.” For Foxcroft residents and friends across the city, LRRC has a golden reputation as the place to be — for swimming, tennis, workouts and classes, or just to socialize and become part of the easy-going vibe.",
    img=f"{IMG}/little_rock_racquet_club_courts.jpg", crumb='<a href="clubs.html">Clubs</a> &nbsp;/&nbsp; LRRC',
    actions=[("Join LRRC", "join.html", True), ("Club hours", "hours.html", False)],
    meta=["3 outdoor pools", "Clay &amp; hard courts", "Legendary pool parties"], page=True,
) + split(
    "Dive into the experience", "01", 'Three pools, one <span class="serif">happy place</span>',
    ["From biggest to smallest: a 50-meter lap pool down the scenic, pine-topped hill, a 25-yard lap/rec pool with a three-story slide and diving board, and a redesigned, expanded Kiddie Pool with fun water features and shaded areas for the littlest swimmers.",
     "Come for laps at dawn, a day of play in the sun, or a calm evening swim. Once the weather turns, we enclose the 25-yard pool in a giant inflatable bubble for year-round swimming."],
    f"{IMG}/little_rock_racquet_club_courts.jpg", "Pools at LRRC", cta=("Explore aquatics", "aquatics.html"), tag="Year-round swim"
) + split(
    "Tennis &amp; more", "02", 'Among the <span class="serif">best</span> in the state',
    ["Our tennis facilities are among the best in Arkansas — 8 clay and 4 hard courts leading to indoor courts and additional gym space — and a popular site for tournaments. Incredible pros are available whether you're competitive or have never held a racquet.",
     "A playground, basketball court, and indoor/outdoor spin area round out the campus, and the legendary family pool parties feature games, bounce houses and swim-in movies."],
    f"{IMG}/tennis_lessons_little_rock_athletic_club.jpg", "Tennis at LRRC", rev=True, cta=("Explore tennis", "tennis.html"), tag="12 courts"
) + split(
    "Inside the club", "03", 'Sauna, gym &amp; <span class="serif">FoxFit</span>',
    ["Locker rooms with sauna, steam rooms and separate hot tubs, with massage therapists right off the locker rooms. Upstairs, a gym floor with a cardio theater and ample weights, plus certified trainers to customize your program.",
     "Unlimited classes start at 5:15 a.m., FoxFit (formerly Foxcroft CrossFit) trains for “The Murphy” each spring, and offerings span Yoga, Pilates, L1FT, SH1FT, Cycling, Barre, Sculpt, Power Push and AquaFit. And don't miss Goldens, our poolside restaurant."],
    f"{IMG}/goldens_happy_couple_food.jpg", "Goldens poolside", cta=("See Goldens", "goldens.html"), tag="Poolside dining"
) + cta_band('Come for the swim. Stay for the <span class="serif">community</span>.', "Happy place, happy people. Try the Racquet Club with a free trial.", f"{IMG}/family_pool_athletic_club.jpg")

downtown_body = hero(
    "Downtown Athletic Club", ["Conquer your workout.", 'Conquer the <span class="serif">day</span>.'],
    "It's a small gym in a big office building downtown. Convenient if you're already there. Classes and showers available. Nice view of the river. Excellent training staff. And time left to conquer the day.",
    img=f"{IMG}/img_2114.jpg", crumb='<a href="clubs.html">Clubs</a> &nbsp;/&nbsp; Downtown',
    actions=[("Join Downtown", "join.html", True), ("Hours", "hours.html", False)],
    meta=["In the office tower", "River views", "Classes &amp; showers"], page=True,
) + f"""
<section class="section section--flush"><div class="gallery wrap">
  <div class="g-item g-item--a reveal-img"><img src="{IMG}/img_2117.jpg" alt="Downtown Athletic Club" loading="lazy"></div>
  <div class="g-item g-item--b reveal-img"><img src="{IMG}/img_2123.jpg" alt="Downtown gym floor" loading="lazy"></div>
  <div class="g-item g-item--c reveal-img"><img src="{IMG}/img_2126.jpg" alt="Downtown equipment" loading="lazy"></div>
</div></section>
""" + split(
    "Made for the workday", "01", 'Fitness that fits your <span class="serif">lunch hour</span>',
    ["No contract required, available for anyone 18+. Drop in before work, at lunch or after — get a great workout with excellent training staff, take a class, hit the showers, and head back upstairs with time to spare.",
     "Sometimes the best gym is the one that's already where you are."],
    f"{IMG}/img_2129.jpg", "Downtown Athletic Club", cta=("Join Downtown", "join.html"), tag="No contract"
) + cta_band('The most <span class="serif">convenient</span> workout downtown', "Join month-to-month with no contract, and make the most of every workday.", f"{IMG}/img_2121.jpg")

# ============================================================ AMENITIES
def amenity_page(slug, title, lead, img, paras, tag, others_intro="More to explore"):
    body = hero("Amenities", [title] if len(title.split())==1 else [title.split()[0], '<span class="serif">'+' '.join(title.split()[1:])+'</span>'],
        lead, img=f"{IMG}/{img}", crumb=f'<a href="amenities.html">Amenities</a> &nbsp;/&nbsp; {title}',
        actions=[("Join Now","join.html",True),("All amenities","amenities.html",False)], page=True)
    secs = ""
    for i,(h,p,im,rev) in enumerate(paras,1):
        secs += split(tag, f"{i:02d}", h, p, f"{IMG}/{im}", title, rev=rev)
    return body + secs + cta_band(f'Come see it for <span class="serif">yourself</span>', "It's all part of Club life. Start with a free trial.", f"{IMG}/{img}")

amenities_body = hero(
    "Amenities", ["More great", '<span class="serif">stuff</span>'],
    "Beyond the courts, pools and weights, Club life is full of the little things that make it home — a poolside grill, a recovery lounge, day care for the kids, locker rooms worth lingering in, and a pro shop stocked with everything you forgot.",
    img=f"{IMG}/locker_room_lounge_little_rock_athletic_club.jpg", crumb="Amenities",
    actions=[("Join Now", "join.html", True)], page=True,
) + f"""
<section class="section"><div class="wrap"><div class="cards-head">
  <div><p class="eyebrow"><span class="num">01</span> Eight ways to enjoy the club</p><h2 class="h-display reveal" style="font-size:clamp(34px,4.6vw,72px)">Beyond the <span class="serif">workout</span></h2></div></div>
  <div class="card-grid" data-stagger>
    <a class="card" href="blue-court-grill.html"><div class="card__media"><img src="{IMG}/bluecourtgrill.jpg" alt="Blue Court Grill" loading="lazy"><span class="card__num">01</span><div class="card__label"><h3>Blue Court Grill</h3><span class="go">Explore →</span></div></div></a>
    <a class="card" href="cardio-weights.html"><div class="card__media"><img src="{IMG}/strength_training_cardio_weights.jpg" alt="Cardio and Weights" loading="lazy"><span class="card__num">02</span><div class="card__label"><h3>Cardio &amp; Weights</h3><span class="go">Explore →</span></div></div></a>
    <a class="card" href="chill.html"><div class="card__media"><img src="{IMG}/chill_recovery_room.jpg" alt="CHILL recovery" loading="lazy"><span class="card__num">03</span><div class="card__label"><h3>CHILL Recovery</h3><span class="go">Explore →</span></div></div></a>
    <a class="card" href="day-care.html"><div class="card__media"><img src="{IMG}/daycare_smiling_baby.jpg" alt="Day Care" loading="lazy"><span class="card__num">04</span><div class="card__label"><h3>Day Care</h3><span class="go">Explore →</span></div></div></a>
    <a class="card" href="goldens.html"><div class="card__media"><img src="{IMG}/goldens_happy_couple_food.jpg" alt="Goldens" loading="lazy"><span class="card__num">05</span><div class="card__label"><h3>Goldens</h3><span class="go">Explore →</span></div></div></a>
    <a class="card" href="down-under-center.html"><div class="card__media"><img src="{IMG}/down_under_center_maze.jpg" alt="Down Under Center" loading="lazy"><span class="card__num">06</span><div class="card__label"><h3>Down Under Center</h3><span class="go">Explore →</span></div></div></a>
    <a class="card" href="locker-rooms.html"><div class="card__media"><img src="{IMG}/locker_room_lounge_little_rock_athletic_club.jpg" alt="Locker Rooms" loading="lazy"><span class="card__num">07</span><div class="card__label"><h3>Locker Rooms</h3><span class="go">Explore →</span></div></div></a>
    <a class="card" href="pro-shop.html"><div class="card__media"><img src="{IMG}/img_7322.jpg" alt="Pro Shop" loading="lazy"><span class="card__num">08</span><div class="card__label"><h3>Pro Shop</h3><span class="go">Explore →</span></div></div></a>
  </div>
</div></section>
""" + cta_band('It\'s the little things that make it <span class="serif">home</span>', "Tour any club and see why members linger long after the workout's done.", f"{IMG}/goldens_little_rock_raquet_club.jpg")

bcg_body = amenity_page("blue-court-grill", "Blue Court Grill",
    "Need food to fuel superior athletic achievement? Or just want a sandwich, a drink and one of the most unique vantage points in the city? Blue Court Grill at Athletic overlooks our “swimming pool blue” tennis courts — a full-service restaurant to enjoy with members and guests.",
    "bluecourtgrill.jpg",
    [("Eat with a <span class=\"serif\">view</span>", ["A delicious selection of menu items, served overlooking the courts. Grab a bite before your match, refuel after, or settle in to watch others exert themselves while you relax. It's the perfect venue either way."], "goldens_happy_couple_food.jpg", False)],
    "Blue Court Grill")

cw_body = amenity_page("cardio-weights", "Cardio and Weights",
    "To keep you interested and on the equipment — not waiting for it — we've amassed a huge collection of cardio and resistance-training equipment. You're sure to find something that inspires you.",
    "strength_training_cardio_weights.jpg",
    [("Top-grade, <span class=\"serif\">everywhere</span>", ["A 12-screen cardio theater, four workout floors, a half-acre of space, and an indoor track for any weather. We order only the best cardio, weights and strength equipment, plus Peloton and Keiser bikes for private interactive workouts."], "cardio_weights_north_little_rock.jpg", False),
     ("Never a <span class=\"serif\">wait</span>", ["The floors stay busy but never crowded, so you can move through your workout without standing around. Free weights, machines, functional training and group cycling — it's all here."], "cycling_happy_little_rock.jpg", True)],
    "Cardio &amp; Weights")

chill_body = amenity_page("chill", "CHILL",
    "If you've explored what the best-trained athletes do to improve performance, you've noticed recovery has become a major part of the conversation. Or, closer to home: if those two morning-after Advil are creeping toward three, you may have a recovery question on your hands. CHILL is the answer.",
    "chill_recovery_room.jpg",
    [("Recover like an <span class=\"serif\">athlete</span>", ["A dedicated recovery space designed to help you bounce back faster, move better and feel great — so you can train hard and keep coming back. Recovery isn't a luxury anymore; it's part of the work."], "img_9788_1.jpg", False)],
    "CHILL Recovery")

daycare_body = amenity_page("day-care", "Day Care",
    "Our trained and caring staff do everything possible to make your child feel comfortable and happy while you work out, play tennis, visit with friends, or take part in the many activities and services at the Clubs.",
    "daycare_smiling_baby.jpg",
    [("Happy kids, <span class=\"serif\">relaxed</span> parents", ["A warm, safe, supervised space for your littlest ones so you can focus on your workout. Our certified staff love looking after babies and toddlers — and the kids love coming."], "little_girl_coloring_crayons.jpg", False)],
    "Day Care")

goldens_body = amenity_page("goldens", "Goldens",
    "“I'm starving” usually pops up somewhere between drying off and finding flip flops after a full day at the pool. Before “What's for…” is even out, members and guests at the Racquet Club can march the whole crew — dripping wet or not — to our family-friendly poolside restaurant.",
    "goldens_happy_couple_food.jpg",
    [("Poolside, <span class=\"serif\">family-friendly</span>", ["Stave off the “I'm starving” emergency without leaving the pool deck. Goldens keeps the whole crew fed and happy so the fun never has to stop."], "goldens_little_rock_raquet_club.jpg", False)],
    "Goldens")

duc_body = amenity_page("down-under-center", "Down Under Center",
    "It never fails to make kids' eyes go wide when they see it. The Down Under Center is a kids-only zone with a basketball court, party and craft rooms, and a four-story adventure maze — the easiest birthday party you'll ever throw.",
    "down_under_center_maze.jpg",
    [("Four stories of <span class=\"serif\">fun</span>", ["Wear out their energy in the maze, shoot hoops on the kids' court, or host a party in the craft rooms. Bring your own cake and let us handle the wide-eyed wonder."], "kids_playing_gym_happy.jpg", False),
     ("Kids-only <span class=\"serif\">zone</span>", ["A safe, supervised space built entirely for the younger crowd, so they get their own adventure while you get your workout."], "kids_down_under_center.jpg", True)],
    "Down Under Center")

locker_body = amenity_page("locker-rooms", "Locker Rooms",
    "We want every part of your Club experience to exceed expectations — and the locker rooms are no exception. Designed for functionality, comfort and performance to help you prepare for, or wind down after, your time at the Clubs.",
    "locker_room_lounge_little_rock_athletic_club.jpg",
    [("Spa-grade <span class=\"serif\">comfort</span>", ["Both the women's and men's areas feature a whirlpool, sauna, steam room, showers, towel service, TV and a lounge for relaxing before and after your workout — plus plenty of complimentary, full-size lockers for your gear."], "jacuzzi_little_rock_athletic_club.jpg", False)],
    "Locker Rooms")

proshop_body = amenity_page("pro-shop", "Pro Shop",
    "Along with Wilson, Head, Yonex and Babolat racquets, Athletic's recently renovated Pro Shop stocks the accessories and essentials that get worn out, lost or left behind — apparel, socks, sunglasses and grip tape.",
    "img_7322.jpg",
    [("Gear up &amp; <span class=\"serif\">try before you buy</span>", ["For paddle players we carry Vulcan, Onix and Head. We offer racquet-stringing services, and our “try before you buy” rental program lets you take racquets and paddles for a day or overnight before you commit."], "paddles.png", False)],
    "Pro Shop")

# ============================================================ HAPPENINGS (CMS-driven)
happenings_body = hero(
    "Happenings", ["Always something", '<span class="serif">going on</span>'],
    "Camps, leagues, tournaments, themed mixers and family celebrations. There's always a reason to come to the club — and bring the whole crew.",
    img=f"{IMG}/community_little_rock_athletic.jpg", crumb="Happenings",
    actions=[("Join the fun", "join.html#trial", True)], page=True,
) + f"""
<section class="section"><div class="wrap">
  <div class="cards-head"><div><p class="eyebrow"><span class="num">01</span> What's on</p><h2 class="h-display reveal" style="font-size:clamp(34px,4.6vw,72px)">This season at <span class="serif">the clubs</span></h2></div></div>
  <div class="card-grid" data-stagger>
    {''.join(f'<a class="card" href="{cms_link(e.get("link","#"))}"><div class="card__media card__media--wide"><img src="{cms_img(e.get("image"))}" alt="{e.get("title","")}" loading="lazy"><span class="card__num">{fmt_date(e.get("date"))}{" · "+e.get("club") if e.get("club") else ""}</span><div class="card__label"><h3>{e.get("title","")}</h3></div></div><div class="card__below"><p>{e.get("_body","")[3:-4]}</p></div></a>' for e in EVENTS)}
  </div>
</div></section>
""" + cta_band('There\'s always room for <span class="serif">one more</span>', "Members and guests welcome at most happenings. Come Play On with us this season.", f"{IMG}/family_pool_athletic_club.jpg")


# ============================================================ JOIN
TIERS = [
    ("Young Individual", "For individuals under 30. The best years to build a lifelong habit — at the best rate."),
    ("Individual", "For individuals ages 30–61. Full access to everything the club offers, your way."),
    ("Senior Individual", "For individuals 62+. Stay active, stay social, stay you."),
    ("Couple", "Two adults from the same household — train together, compete together, unwind together."),
    ("Senior Couple", "Available when either party turns 62. Decades of fitness, side by side."),
    ("Family", "Married couples, domestic partners or any two adults from the same immediate family, plus their children under 25."),
    ("Senior Family", "A family membership where one adult has reached 62 — kids under 25 included."),
    ("+ Kids", "Add children under 25 to most memberships for just $17 per month, per child."),
]
join_body = hero(
    "Join The Athletic Clubs", ["Find your", '<span class="serif">membership</span>'],
    "Join now and get $100 worth of guest passes — with no contract, ever. Pick the club (or clubs) that fit your life and the tier that fits your stage, and our membership team will take it from there.",
    img=f"{IMG}/smiling_girls_gym.jpg", crumb="Join",
    actions=[("Start a Free Trial", "#trial", True), ("See the clubs", "clubs.html", False)],
    meta=["$100 in guest passes", "No contract required", "Kids under 25 add $17/mo"], page=True,
) + f"""
<section class="section"><div class="wrap">
  <div class="cards-head"><div><p class="eyebrow"><span class="num">01</span> Choose your club</p><h2 class="h-display reveal" style="font-size:clamp(34px,4.6vw,72px)">One club, or <span class="serif">all three</span></h2></div></div>
  <div class="card-grid card-grid--2" data-stagger>
    <a class="card" href="lrac.html"><div class="card__media card__media--wide"><img src="{IMG}/little_rock_athletic_club.jpg" alt="LRAC" loading="lazy"><div class="card__label"><h3>Little Rock Athletic Club</h3></div></div><div class="card__below"><p>The flagship. Tennis, pickleball, racquetball, basketball, two pools, a half-acre of cardio &amp; weights, RYDE, RazorFit and the kids' Down Under Center.</p></div></a>
    <a class="card" href="lrrc.html"><div class="card__media card__media--wide"><img src="{IMG}/little_rock_racquet_club_courts.jpg" alt="LRRC" loading="lazy"><div class="card__label"><h3>Little Rock Racquet Club</h3></div></div><div class="card__below"><p>The neighborhood hangout. Three outdoor pools, clay &amp; hard courts, FoxFit, Goldens poolside dining and legendary parties.</p></div></a>
    <a class="card" href="downtown.html"><div class="card__media card__media--wide"><img src="{IMG}/img_2114.jpg" alt="Downtown" loading="lazy"><div class="card__label"><h3>Downtown Athletic Club</h3></div></div><div class="card__below"><p>The workday gym in a downtown office tower. Classes, showers, river views, no contract — anyone 18+.</p></div></a>
    <div class="card"><div class="card__media card__media--wide"><img src="{IMG}/community_little_rock_athletic.jpg" alt="All Access" loading="lazy"><div class="card__label"><h3>All-Access</h3></div></div><div class="card__below"><p>The run of all three clubs on a single membership. The most options, the most freedom — go wherever your day takes you.</p></div></div>
  </div>
</div></section>
<section class="section section--light"><div class="wrap">
  <div class="cards-head"><div><p class="eyebrow"><span class="num">02</span> A tier for every stage</p><h2 class="h-display reveal" style="font-size:clamp(34px,4.6vw,72px)">Memberships, your <span class="serif">way</span></h2></div>
  <p class="body-copy reveal" style="max-width:34ch">No contracts. $100 in guest passes when you join. Final pricing is confirmed with our membership team — quick, friendly, no pressure.</p></div>
  <div class="rows reveal">{''.join(f'<div class="row-item"><span class="row-item__idx">{i:02d}</span><span class="row-item__title">{n}</span><span class="row-item__desc">{d}</span><span class="row-item__arrow">→</span></div>' for i,(n,d) in enumerate(TIERS,1))}</div>
</div></section>
""" + form_section(
    "trial", "03", "Ready to try?",
    'Your free trial is <span class="serif">waiting</span>',
    "Come see why our members never want to leave. Tell us which club you're curious about and we'll set up a free trial and a tour — no pressure, no contract, just a chance to find your fit.",
    "Claim My Free Trial", light=False,
) + cta_band('Where commitment meets <span class="serif">community</span>', "Join now for $100 in guest passes and no contract — and start playing on.", f"{IMG}/family_pool_athletic_club.jpg", primary=("Start Free Trial","#trial"), secondary=None)

# ============================================================ HOURS
hours_body = hero(
    "Hours", ["When we're", '<span class="serif">open</span>'],
    "Each club keeps its own hours. Here's when you can come Play On.",
    img=f"{IMG}/little_rock_athletic_club.jpg", crumb="Hours",
    actions=[("Talk to us", "about.html#contact", True)], page=True,
) + f"""
<section class="section"><div class="wrap"><div class="sched" data-stagger>
  <div class="sched__col"><h4>Little Rock Athletic Club</h4><span class="where">The flagship</span><dl>
    <div><dt>Mon–Thu</dt><dd>5:00a – 9:00p</dd></div><div><dt>Friday</dt><dd>5:00a – 8:00p</dd></div>
    <div><dt>Saturday</dt><dd>7:00a – 8:00p</dd></div><div><dt>Sunday</dt><dd>7:00a – 8:00p</dd></div></dl></div>
  <div class="sched__col"><h4>Little Rock Racquet Club</h4><span class="where">The hangout</span><dl>
    <div><dt>Mon–Fri</dt><dd>5:00a – 9:00p</dd></div><div><dt>Saturday</dt><dd>7:00a – 8:00p</dd></div>
    <div><dt>Sunday</dt><dd>8:00a – 8:00p</dd></div></dl></div>
  <div class="sched__col"><h4>Downtown Athletic Club</h4><span class="where">The workday gym</span><dl>
    <div><dt>Mon–Thu</dt><dd>5:00a – 7:00p</dd></div><div><dt>Friday</dt><dd>5:00a – 3:00p</dd></div>
    <div><dt>Sat–Sun</dt><dd>Closed</dd></div></dl></div>
</div>
<p class="body-copy reveal" style="margin-top:26px">Department hours (membership, business, reservations, Down Under Center, Day Care, Blue Court Grill, Pro Shop, Physical Therapy) and holiday schedules vary by club — call <a href="tel:5012253600" style="color:var(--accent)">(501) 225-3600</a> or ask the front desk for the full breakdown.</p>
</div></section>
""" + cta_band('Come Play <span class="serif">On</span>', "Whatever the hour, there's a club ready for you. Start with a free trial.", f"{IMG}/community_little_rock_athletic.jpg")

# ============================================================ CAREERS / TOOLS / LEGAL
careers_body = hero(
    "Careers", ["Work in a", '<span class="serif">playground</span>'],
    "Genuinely good people gravitate to our clubs. When they do, we hire them, slap a name badge on them, and make sure they stick around a long time — making our club awesome and our members content. Want in?",
    img=f"{IMG}/personal_trainer_smiling_little_rock_athetic_club.jpg", crumb="Careers",
    actions=[("Talk to us", "about.html#contact", True)], page=True,
) + form_section(
    "apply", "01", "Join the team",
    'We have the best job in the <span class="serif">world</span>',
    "Tennis and pickleball pros, swim instructors, personal trainers, group fitness instructors, front-desk hospitality, day-care and youth staff, and more. If you love helping people play on, we'd love to hear from you.",
    "Send My Interest",
) + cta_band('Help people <span class="serif">play on</span>', "Tell us a little about you and where you'd like to fit in. We're always looking for great people.", f"{IMG}/community_little_rock_athletic.jpg", primary=("Apply / Inquire","apply"), secondary=None)

tools_body = hero(
    "Member Tools", ["Your club, in", 'your <span class="serif">hands</span>'],
    "Reserve courts, book classes, manage your account and get the most out of membership — through the app and your member tools.",
    img=f"{IMG}/woman_lifting_weights_little_rock_athletic_club.jpg", crumb="Member Tools",
    actions=[("Get the App", "#", True), ("Class schedule", "classes.html", False)], page=True,
) + f"""
<section class="section"><div class="wrap"><div class="pillars" data-stagger style="grid-template-columns:repeat(3,1fr)">
  <div class="pillar"><span class="pillar__num">01</span><h3>Reserve courts &amp; classes</h3><p>Book tennis, pickleball and racquetball courts a day ahead, and grab your spot in any class — right from the app.</p></div>
  <div class="pillar"><span class="pillar__num">02</span><h3>Guest passes</h3><p>Bring your people. Manage your guest passes and share the club with friends and family.</p></div>
  <div class="pillar"><span class="pillar__num">03</span><h3>Freebies &amp; strategy sessions</h3><p>Book your complimentary strategy session and take advantage of the member freebies you've already paid for.</p></div>
</div></div></section>
""" + cta_band('Make the most of <span class="serif">membership</span>', "Download the app and put the whole club in your pocket.", f"{IMG}/smiling_girls_gym.jpg", primary=("Get the App","#"), secondary=None)

def legal_page(title, intro):
    return hero(title, [title], intro, img=f"{IMG}/locker_room_lounge_little_rock_athletic_club.jpg", crumb=title, page=True) + f"""
<section class="section section--tight"><div class="wrap" style="max-width:820px">
  <p class="body-copy reveal">This is a redesign demonstration of lrac.com. The full {title.lower()} from The Athletic Clubs applies to all members and guests. For the complete, current policy, please contact us at <a href="tel:5012253600" style="color:var(--accent)">(501) 225-3600</a> or visit any club's front desk.</p>
  <p class="body-copy reveal">The Athletic Clubs are committed to a welcoming, inclusive experience for every member and guest, online and in our clubs. If you have any trouble using this site or need assistance, we're happy to help.</p>
</div></section>"""
privacy_body = legal_page("Privacy Policy", "How The Athletic Clubs collect, use and protect your information.")
terms_body = legal_page("Terms of Use", "The terms that govern your use of our website and membership.")

# ============================================================ BUILD ALL
PAGES = [
    ("index.html", "The Athletic Clubs | Little Rock | Find Your Fit", "Three Little Rock clubs, one community — tennis, pickleball, fitness, aquatics, classes, youth camps and more. Where commitment meets community. Start a free trial.", "", home_body),
    ("about.html", "About | The Athletic Clubs", "Play On. A big, diverse family of tennis players, swimmers, lifters and more — driven by five core values: Fun, Family, Hospitality, Integrity and Care.", "", about_body),
    ("clubs.html", "Our Clubs | The Athletic Clubs", "Little Rock Athletic Club, Little Rock Racquet Club and Downtown Athletic Club — three clubs, one community, one All-Access membership.", "clubs.html", clubs_body),
    ("lrac.html", "Little Rock Athletic Club | The Flagship", "The place with it all — 13 tennis courts, two pools, basketball, racquetball, a half-acre of cardio &amp; weights, RYDE, RazorFit and the kids' Down Under Center.", "clubs.html", lrac_body),
    ("lrrc.html", "Little Rock Racquet Club | Pools &amp; Tennis", "The neighborhood hangout in Foxcroft — three outdoor pools, clay &amp; hard tennis courts, FoxFit, Goldens poolside dining and legendary pool parties.", "clubs.html", lrrc_body),
    ("downtown.html", "Downtown Athletic Club | The Workday Gym", "A convenient gym in a downtown office tower — classes, showers, river views and excellent training staff. No contract, anyone 18+.", "clubs.html", downtown_body),
    ("tennis.html", "Tennis | The Athletic Clubs", "Indoor, outdoor and clay tennis for leagues, lessons, USTA teams and juniors — with the best pros in Little Rock. Adult Learn to Play in 8 weeks.", "tennis.html", tennis_body),
    ("pickleball.html", "Pickleball | The Athletic Clubs", "Pickleball with a club vibe — open play, leagues, clinics, private lessons, tournaments and mixers, wrapped in everything that makes club life special.", "pickleball.html", pickleball_body),
    ("racquetball.html", "Racquetball | The Athletic Clubs", "Two glass-enclosed racquetball courts, complimentary for members. Strategy, agility and a full-body workout in about 45 minutes.", "", racquetball_body),
    ("basketball.html", "Basketball | The Athletic Clubs", "Six goals, three courts and a Basketball Academy for all ages at the Little Rock Athletic Club. Summer camp registering now.", "", basketball_body),
    ("aquatics.html", "Aquatics | The Athletic Clubs", "Six pools, year-round indoor swimming, swim lessons, AquaFit, Masters Swim, rowing and the top-ranked Arkansas Dolphins swim team.", "aquatics.html", aquatics_body),
    ("fitness.html", "Fitness | The Athletic Clubs", "A half-acre of cardio and weights, free member strategy sessions, RazorFit, RYDE, Best Level and certified personal trainers — fitness, your way.", "fitness.html", fitness_body),
    ("personal-training.html", "Personal Training | The Athletic Clubs", "Certified personal trainers build a plan around you — every level, every goal. Start with a free strategy session.", "fitness.html", pt_body),
    ("classes.html", "Group Classes | The Athletic Clubs", "100+ weekly group classes, all included — Yoga, Barre, Pilates, RYDE cycling, RazorFit, Sculpt and more. Welcoming for every body.", "", classes_body),
    ("therapy.html", "Therapy &amp; Massage | The Athletic Clubs", "Concierge physical therapy with no referral needed, plus therapeutic massage right off the locker rooms. Do better, feel better, heal better.", "", therapy_body),
    ("youth.html", "Youth &amp; Camps | The Athletic Clubs", "Camps, state-licensed after-school care, sports academies, the LEAP room, the Down Under Center and birthday parties — fitness as a family affair.", "", youth_body),
    ("amenities.html", "Amenities | The Athletic Clubs", "Blue Court Grill, CHILL recovery, day care, Goldens, the Down Under Center, spa-grade locker rooms and the Pro Shop — the little things that make club life home.", "amenities.html", amenities_body),
    ("blue-court-grill.html", "Blue Court Grill | The Athletic Clubs", "A full-service restaurant overlooking the “swimming pool blue” tennis courts at the Athletic Club.", "amenities.html", bcg_body),
    ("cardio-weights.html", "Cardio &amp; Weights | The Athletic Clubs", "A 12-screen cardio theater, four workout floors, a half-acre of top-grade equipment, an indoor track, Peloton and Keiser bikes.", "amenities.html", cw_body),
    ("chill.html", "CHILL Recovery | The Athletic Clubs", "A dedicated recovery space to help you bounce back faster, move better and feel great.", "amenities.html", chill_body),
    ("day-care.html", "Day Care | The Athletic Clubs", "Trained, caring staff look after your littlest ones while you work out, play tennis or unwind.", "amenities.html", daycare_body),
    ("goldens.html", "Goldens | The Athletic Clubs", "The family-friendly poolside restaurant at the Little Rock Racquet Club.", "amenities.html", goldens_body),
    ("down-under-center.html", "Down Under Center | The Athletic Clubs", "A kids-only zone with a basketball court, craft rooms and a four-story adventure maze.", "amenities.html", duc_body),
    ("locker-rooms.html", "Locker Rooms | The Athletic Clubs", "Whirlpool, sauna, steam room, showers, towel service and lounges — spa-grade comfort in every locker room.", "amenities.html", locker_body),
    ("pro-shop.html", "Pro Shop | The Athletic Clubs", "Wilson, Head, Yonex and Babolat racquets, pickleball paddles, stringing services and a try-before-you-buy rental program.", "amenities.html", proshop_body),
    ("happenings.html", "Happenings | The Athletic Clubs", "Camps, leagues, tournaments, themed mixers and family celebrations — there's always something going on at the clubs.", "", happenings_body),
    ("join.html", "Join | The Athletic Clubs", "Join now for $100 in guest passes with no contract. Choose one club or All-Access, pick your tier, and start a free trial.", "", join_body),
    ("hours.html", "Hours | The Athletic Clubs", "Club hours for the Little Rock Athletic Club, Little Rock Racquet Club and Downtown Athletic Club.", "", hours_body),
    ("careers.html", "Careers | The Athletic Clubs", "Work in a playground. Tennis and pickleball pros, trainers, instructors, hospitality and youth staff — help people play on.", "", careers_body),
    ("your-tools.html", "Member Tools | The Athletic Clubs", "Reserve courts and classes, manage guest passes, book strategy sessions and get the most from membership.", "", tools_body),
    ("privacy.html", "Privacy Policy | The Athletic Clubs", "How The Athletic Clubs collect, use and protect your information.", "", privacy_body),
    ("terms.html", "Terms of Use | The Athletic Clubs", "The terms that govern your use of our website and membership.", "", terms_body),
    ("blog.html", "Blog | The Athletic Clubs", "Club news, member spotlights, training tips and behind-the-scenes fun from all three Athletic Clubs.", "blog.html", blog_index_body()),
]

for fn, title, desc, active, body in PAGES:
    page(fn, title, desc, active, body)

# CMS-driven blog posts (live in /blog/)
for p in POSTS:
    page_sub(f"blog/{p['_slug']}.html",
             f"{p.get('title','Post')} | The Athletic Clubs Blog",
             p.get("excerpt", "")[:160], blog_post_body(p))

print("\nDone:", len(PAGES) + len(POSTS), "pages (", len(POSTS), "blog posts )")
