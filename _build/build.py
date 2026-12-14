#!/usr/bin/env python3
"""Generates the static Solascent pages into ../solascent-website/.
Run:  python3 _build/build.py
Edit copy/structure here, then re-run. Output is plain HTML (no framework)."""
import os, hashlib
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "solascent-website")

def _v(rel):
    with open(os.path.join(OUT, rel), "rb") as fh: return hashlib.md5(fh.read()).hexdigest()[:8]
V_CSS, V_JS, V_CFG = _v("css/styles.css"), _v("js/main.js"), _v("js/config.js")

F = {
 "ancient-amber":      dict(k="dark",   name="Ancient Amber",      tag="Sacred Amber",         mood="A rich, velvety blend of amber, spices, and sensual woods.",      theme="t-dark",   contour="#dfbe6b", note="black slate with brass contour",  n=1),
 "mon-cherry": dict(k="cherry", name="Mon Cherry", tag="The Secret Garden", mood="A playful expression of fruity florals and modern romance.",     theme="t-cherry", contour="#6E1B38", note="plum and crimson stone",          n=2),
 "apple-pine":  dict(k="apple",  name="Apple Pine",  tag="Root & Ripe",         mood="Crisp orchard fruit meets aromatic spices and evergreen woods.", theme="t-apple",  contour="#dfbe6b", note="cinnamon bark and amber",         n=3),
}
ORDER = ["ancient-amber", "mon-cherry", "apple-pine"]
NAV_L = [("Ancient Amber", "ancient-amber.html"), ("Mon Cherry", "mon-cherry.html"), ("Apple Pine", "apple-pine.html")]
NAV_R = [("About Us", "about.html"), ("Shop", "shop.html"), ("Contact Us", "contact.html")]
NAV = [("Home", "index.html"), ("About Us", "about.html"), ("Shop", "shop.html")] + NAV_L + [("Contact Us", "contact.html")]
SUB = {"Home": "", "About Us": "Our story", "Shop": "All diffusers", "Ancient Amber": "Sacred Amber", "Mon Cherry": "The Secret Garden",
       "Apple Pine": "Root &amp; Ripe", "Contact Us": ""}
SITE = "Solascent"
FONTS = "https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,400;1,500&family=DM+Mono:wght@400;500&family=Hanken+Grotesk:wght@400;500;600&display=swap"

def ph(t): return f'<span class="ph">{t}</span>'

def logo(cls="", pos=""):
    return (f'<a class="logo {cls}" href="index.html" aria-label="Solascent home">'
            '<img class="mk" src="assets/img/logo-mark-light.png" alt="" width="34" height="34">'
            '<img class="wm" src="assets/img/logo-wordmark-light.png" alt="Solascent" width="120" height="15"></a>')

def head(title, desc, theme, img="assets/img/ancient-amber.jpg", file=""):
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{img}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#0B0B0A">
<link rel="icon" href="assets/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="{FONTS}">
<link rel="stylesheet" href="css/styles.css?v={V_CSS}">
</head>
<body class="{theme}">
<a class="skip" href="#main">Skip to content</a>
'''

CART_SVG = '<svg viewBox="0 0 26 26" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><path d="M5 9h16l-1.2 13.2H6.2z"/><path d="M9 11V8a4 4 0 0 1 8 0v3"/></svg>'

def lockup(on_light=False):
    # on_light: gold sun + dark lettering, for light headers (Mon Cherry page)
    src = "logo-lockup-dark.png" if on_light else "logo-lockup-light.png"
    return ('<a class="logo center" href="index.html" aria-label="Solascent home">'
            f'<img src="assets/img/{src}" alt="Solascent" width="700" height="592"></a>')

def cart_btn(extra=""):
    return f'<button class="cart-btn" type="button" data-open-cart aria-label="Open cart"{extra}>{CART_SVG}<span class="badge" hidden>0</span></button>'

def header(active, on_light=False):
    cur = lambda n: ' aria-current="page"' if n == active else ""
    aromas = "".join(f'<a href="{u}"{cur(n)}>{SUB[n]}</a>' for n, u in NAV_L)
    in_aromas = ' aria-current="page"' if active in [n for n, _ in NAV_L] else ""
    # main menu order: Shop, The Aromas, [logo], The Brand, Contact Us
    left = (f'<a href="shop.html"{cur("Shop")}>Shop</a>'
            f'<div class="nav-dd"><button class="dd-btn" type="button" aria-haspopup="true" aria-expanded="false"{in_aromas}>The Aromas</button>'
            f'<div class="dd-menu" role="menu">{aromas}</div></div>')
    right = (f'<a href="about.html"{cur("About Us")}>The Brand</a>'
             f'<a href="contact.html"{cur("Contact Us")}>Contact Us</a>')
    mob_items = ([("Home", "index.html", "Home", ""), ("Shop", "shop.html", "Shop", "All diffusers")]
                 + [(n, u, SUB[n], n) for n, u in NAV_L]
                 + [("About Us", "about.html", "The Brand", "Our story"), ("Contact Us", "contact.html", "Contact Us", "")])
    mob = "".join(f'<a href="{u}"{cur(key)}>{label}<small>{small}</small></a>' for key, u, label, small in mob_items)
    return f'''<header class="site-header">
  <div class="hd-left"><button class="menu-btn" type="button" data-open-menu aria-label="Open menu">Menu</button><nav class="nav" aria-label="Collections">{left}</nav></div>
  {lockup(on_light)}
  <div class="hd-right"><nav class="nav" aria-label="Main">{right}</nav>{cart_btn()}</div>
</header>
<div class="sheet" id="sheet" aria-hidden="true" role="dialog" aria-label="Menu">
  <div class="top"><button type="button" class="menu-close" data-close-menu aria-label="Close menu">×</button>{logo()}{cart_btn(' style="justify-self:end"')}</div>
  <nav aria-label="Mobile">{mob}</nav>
  <div class="foot">{ph("Instagram")} &nbsp; {ph("Social links TBC")}</div>
</div>
'''

def footer():
    return f'''<footer class="site-footer t-dark">
  <div class="news">
    <div><p class="ey" style="color:var(--brass)">Newsletter</p><h2 class="sr">A Little More Scent in Your Inbox.</h2>
      <p>Discover new fragrances, collection launches, and stories from SOLASCENT.</p></div>
    <form id="newsletterForm" novalidate>
      <label class="vh" for="nl-email">Email address</label>
      <div class="nl-row"><input id="nl-email" name="email" type="email" autocomplete="email" placeholder="Your email address" required><button class="btn" type="submit">Subscribe →</button></div>
      <p class="nl-msg" id="nlMsg" role="status"></p>
    </form>
  </div>
  <div class="cols">
    <div><a class="logo foot-logo" href="index.html" aria-label="Solascent home"><img src="assets/img/logo-lockup-light.png" alt="Solascent" width="700" height="592" loading="lazy"></a></div>
    <div><h2>Shop</h2><ul><li><a href="shop.html">Shop All</a></li><li><a href="index.html#collections">Collections</a></li><li>{ph("Gift Sets")}</li></ul></div>
    <div><h2>Support</h2><ul><li><a href="contact.html">Contact</a></li><li>{ph("FAQs")}</li><li>{ph("Shipping &amp; Returns")}</li><li><a href="index.html#care">Product Care</a></li></ul></div>
    <div><h2>Social Media</h2><ul><li>{ph("Instagram")}</li><li>{ph("TikTok")}</li><li>{ph("Facebook")}</li></ul></div>
  </div>
  <div class="base"><span>© 2026 SOLASCENT. All Rights Reserved.</span><span class="legal"><a href="privacy.html">Privacy Policy</a><a href="policy.html">Store Policy</a></span><span class="pay" role="group" aria-label="Payment methods"><img src="assets/img/payments/visa.svg" alt="Visa" width="46" height="29" loading="lazy"><img src="assets/img/payments/mastercard.svg" alt="Mastercard" width="46" height="29" loading="lazy"></span></div>
</footer>
'''

DRAWER = '''<div class="scrim" id="scrim" data-close-cart></div>
<aside class="drawer" id="drawer" aria-hidden="true" role="dialog" aria-label="Cart">
  <div class="dh"><b>Your cart</b><button type="button" id="cartClose" data-close-cart>Close ×</button></div>
  <div class="items" id="cartItems"></div>
  <div class="df">
    <div class="tot"><span>Subtotal</span><span id="cartTotal">—</span></div>
    <small>Shipping and taxes are calculated at checkout.</small>
    <a class="btn full" id="checkout" href="#" aria-disabled="true">Checkout</a>
    <small id="checkoutNote" role="status"></small>
    <button type="button" class="btn ol full" data-close-cart>Continue shopping</button>
  </div>
</aside>
'''

def scripts(extra=""):
    return f'<script src="js/config.js?v={V_CFG}"></script>\n<script src="js/main.js?v={V_JS}"></script>\n{extra}</body>\n</html>\n'

def contour(c):
    return (f'<svg class="contour" viewBox="0 0 1000 120" preserveAspectRatio="none" fill="none" aria-hidden="true">'
            f'<path d="M0 92 C 140 40 260 112 420 70 S 700 30 1000 84" stroke="{c}" stroke-width="1.1" opacity=".8"/>'
            f'<path d="M0 104 C 160 62 280 118 440 88 S 720 52 1000 98" stroke="{c}" stroke-width=".6" opacity=".5"/></svg>')

def plinth(slug, cap="", card=False, alt=""):
    f = F[slug]
    c = ""
    if card:
        c = (f'<a class="fc" href="{slug}.html"><span class="th" style="background-image:url(assets/img/{slug}.jpg);background-color:var(--plinth)"></span>'
             f'<span><span class="nm">{f["name"]}</span><small>120 ml · Reed diffuser</small></span><span aria-hidden="true" style="font-size:20px">→</span></a>')
    cp = f'<span class="cap">{cap}</span>' if cap else ""
    return (f'<div class="pl {f["theme"]}"><img src="assets/img/{slug}.jpg" alt="{alt or f["name"]+" reed diffuser, "+f["tag"]}" width="1400" height="1400">'
            f'<i class="glow"></i>{cp}{c}</div>')

# ---------------- pages ----------------
WORLDS = {
 "ancient-amber":      dict(coll="Sacred Amber",    desc="An exploration of rich amber, warm spices, and sensual woods, creating a deep and lasting atmosphere.", tags="Warm · Spiced · Resinous",
                         line="A rich, velvety blend of amber, spices, and sensual woods.", notes="Saffron · Bergamot · Amber · Cedarwood · Vanilla"),
 "mon-cherry": dict(coll="The Secret Garden", desc="A whimsical world of blooming florals, luscious fruits, and enchanting combinations.", tags="Floral · Fruity · Luminous",
                         line="A playful expression of fruity florals and modern romance.", notes="Cherry · Magnolia · Rose · Musk · Amber"),
 "apple-pine":  dict(coll="Root &amp; Ripe", desc="Where juicy fruits meet aromatic spices and grounding woods. A balance of freshness and warmth.", tags="Fruity · Spiced · Woody",
                         line="Crisp orchard fruit meets aromatic spices and evergreen woods.", notes="Green Apple · Cinnamon · Pine · Cedarwood · Musk"),
}

SCENES = {
    "ancient-amber": ("ancient-amber-scene.jpg", "Ancient Amber reed diffuser beside its box on a black marble shelf"),
    "mon-cherry": ("mon-cherry-scene.jpg", "Mon Cherry reed diffuser beside its box on pink marble with cherry blossom petals"),
    "apple-pine": ("apple-pine-scene.jpg", "Apple Pine reed diffuser beside its box on travertine with a red apple and cinnamon stick"),
}
HOME_THEME = {"ancient-amber": "t-light", "mon-cherry": "t-light", "apple-pine": "t-light"}

def fcard(slug):
    f = F[slug]
    return (f'<a class="fc" href="{slug}.html"><span class="th" style="background-image:url(assets/img/{slug}.jpg);background-color:var(--plinth)"></span>'
            f'<span><span class="nm">{f["name"]}</span><small>120 ml · Reed diffuser</small></span><span aria-hidden="true" style="font-size:20px">→</span></a>')

# PLACEHOLDER REVIEWS: dummy content for layout only. Replace with real customer reviews before launch.
REVIEWS = [
    ("Amina K.", "Ancient Amber", "Warm and rich without ever being overpowering. Guests ask about the scent every time they visit.", "AK", "#2b2a27"),
    ("Layla M.", "Mon Cherry", "Soft, floral and a little playful. It makes our entryway feel welcoming the moment you open the door.", "LM", "#7d1e3c"),
    ("Omar S.", "Apple Pine", "Crisp apple with a cosy, spiced finish. The bottle looks as good on the shelf as it smells.", "OS", "#6a4330"),
    ("Nour H.", "Ancient Amber", "Exactly the atmosphere I wanted for my study. Calm, grounded and elegant.", "NH", "#2b2a27"),
    ("Sara A.", "Mon Cherry", "I bought it as a gift and ended up ordering one for myself. The packaging feels truly premium.", "SA", "#7d1e3c"),
    ("Karim T.", "Apple Pine", "It reminds me of autumn evenings at home. Easy to set up and it spreads nicely through the room.", "KT", "#6a4330"),
]

def review_card(i, name, product, text, initials, color):
    more = " more" if i >= 3 else ""
    img = f"assets/img/reviews/client-{i+1}.jpg"
    slug = {"Ancient Amber": "ancient-amber", "Mon Cherry": "mon-cherry", "Apple Pine": "apple-pine"}[product]
    dark = f"assets/img/sig-{slug}.jpg"   # dark texture placeholder; a real client photo (above) shows on top when present
    # only reference the client photo if the file exists (avoids 404s); otherwise show the dark texture
    bg = (f"url({img}),url({dark})" if os.path.exists(os.path.join(OUT, img)) else f"url({dark})")
    has_photo = os.path.exists(os.path.join(OUT, img))
    mark = "" if has_photo else f"<b>{initials}</b>"   # initials only as a fallback when no photo exists
    return (f'<figure class="rev-card{more}"><div class="client"><span class="avatar" style="--c:{color};background-image:{bg}">{mark}</span>'
            f'<div><figcaption class="who">{name}</figcaption><span class="ey">Bought · {product}</span></div></div>'
            f'<p class="stars" aria-label="5 out of 5 stars">★★★★★</p><blockquote>{text}</blockquote></figure>')

def sig_card(slug):
    f = F[slug]; w = WORLDS[slug]
    return f'''<a class="sig {f["theme"]}" href="{slug}.html"><div class="pl"><img src="assets/img/sig-product-{slug}.jpg?v={_v("assets/img/sig-product-" + slug + ".jpg")}" alt="{f["name"]} reed diffuser" loading="lazy"></div>
  <div class="mt" style="background-image:url(assets/img/sig-{slug}.jpg)"><p class="ey">{w["coll"]}</p><h3 class="sr">{f["name"]}</h3><p>{w["line"]}</p><p class="notes-line">{w["notes"]}</p><span class="lnk" style="margin-left:0">(Discover)</span></div></a>
'''

def page_home():
    # three collection panels: side by side, no gaps; hovered panel opens wide (accordion), others narrow
    TRIO = {
        "ancient-amber": ("Sacred Amber", "An exploration of rich amber, warm spices, and sensual woods, creating a deep and lasting atmosphere.", "Warm · Spiced · Resinous"),
        "mon-cherry": ("The Secret Garden", "A whimsical world of blooming florals, luscious fruits, and enchanting combinations.", "Floral · Fruity · Luminous"),
        "apple-pine": ("Root &amp; Ripe", "Where juicy fruits meet aromatic spices and grounding woods. A balance of freshness and warmth.", "Fruity · Spiced · Woody"),
    }
    worlds = '<section class="trio" aria-label="Our collections">'
    for slug in ["mon-cherry", "ancient-amber", "apple-pine"]:   # left, middle, right
        fn = f"assets/img/trio-{slug}.jpg"
        name, desc, notes = TRIO[slug]
        worlds += (f'<article class="tr-p tr-{slug}"><img src="{fn}?v={_v(fn)}" alt="" decoding="async">'
                   f'<p class="tr-t" aria-hidden="true">{name}</p>'
                   f'<div class="tr-c"><h3 class="tr-h">{name}</h3><p class="tr-d">{desc}</p><p class="tr-n">{notes}</p>'
                   f'<a class="btn tr-go" href="{slug}.html">Explore {name} &rarr;</a></div></article>')
    worlds += '</section>\n'
    sig = ""
    for slug in ORDER:
        sig += sig_card(slug)
    care_steps = [
        ("01", "Set it up", "Remove the stopper and insert the reeds into the fragrance bottle. Allow them to absorb the fragrance for 5–6 hours.", "Hand inserting the reeds into the diffuser bottle"),
        ("02", "Let the scent flow", "Place your diffuser in a suitable area where air can circulate naturally, allowing the fragrance to disperse throughout your space.", "Hand placing the diffuser on a console table"),
        ("03", "Refresh your fragrance", "Turn the reeds periodically to refresh the fragrance and maintain its presence.", "Hand turning the reeds of the diffuser"),
        ("04", "Handle with care", "Keep away from direct sunlight, heat, and flames. Avoid contact with skin and eyes, and keep out of reach of children and pets. Do not ingest.", "Hand setting the diffuser safely on a shelf")]
    care = "".join(
        f'<article class="ch-p ch-step"><div class="ch-tx"><div class="nu" aria-hidden="true">{n}</div><h3>{t}</h3><p>{d}</p></div>'
        f'<div class="ch-im"><img src="assets/img/care-step-{i}.jpg?v={_v("assets/img/care-step-" + str(i) + ".jpg")}" alt="{alt}" width="1200" height="1490" decoding="async"></div></article>'
        for i, (n, t, d, alt) in enumerate(care_steps, 1))
    reviews = "".join(review_card(i, *r) for i, r in enumerate(REVIEWS))
    body = f'''<main id="main">
<section class="hero-brand t-dark" aria-labelledby="h1">
  <div class="bg"><img src="assets/img/hero.jpg?v={_v("assets/img/hero.jpg")}" alt="Three Solascent reed diffusers on a dark reflective surface: Cherry Mongolia, Apple Cinnamon and Dark Amber" fetchpriority="high"></div>
  <div class="tx"><h1 class="sr" id="h1"><span class="ln">Every Space Has a Soul.</span><em class="ln">Give It a Scent.</em></h1>
    <p>Thoughtfully crafted home fragrances to make every space unmistakably yours.</p>
    <div class="cta"><a class="btn" href="shop.html">Shop Now →</a></div></div>
</section>

<section class="band t-light story-band" id="story" aria-labelledby="h-story">
  <div class="sb-stick">
    <p class="ey">02 — Brand story</p>
    <div class="story"><h2 class="sr" id="h-story" data-scrub>Some Places Stay With You. Some Scents Make Them.</h2>
      <div class="bd"><p class="q">A familiar room. A quiet morning. A moment you wish could last a little longer.</p>
        <p>We believe scent has the power to turn ordinary spaces into personal experiences. Through the art of fragrance, we bring atmosphere, emotion, and everyday rituals together.</p>
        <p><a class="btn" href="about.html">Read more about Solascent →</a></p></div></div>
  </div>
</section>

<section class="parallax" id="collections" aria-labelledby="h-coll">
  <div class="pbg"><img src="assets/img/collections-bg.jpg?v={_v("assets/img/collections-bg.jpg")}" alt="A reed diffuser on a sunlit coffee table beside old books and a ceramic cup" loading="lazy"></div>
  <div class="pcon">
    <p class="ey">Discover our collections · Three worlds, three experiences</p>
    <h2 class="sr h2" id="h-coll">Find Your World of Scent.</h2>
    <p class="sub">Three distinctive fragrance collections, each with its own character, mood, and olfactory identity.</p>
    <a class="btn" href="shop.html" style="margin-top:10px">Shop Now →</a>
  </div>
</section>
{worlds}

<section class="band t-dark sig-band" aria-labelledby="h-sig">
  <div class="sig-head"><div class="sig-txt">
  <p class="ey">04 — Signature scents · Find your signature</p>
  <h2 class="sr h2" id="h-sig" style="margin-top:14px"><span class="ln">Every Scent Has a Story.</span><span class="ln">Which One Is Yours?</span></h2>
  <p class="sub">Discover the notes, ingredients, and distinctive character behind our fragrances.</p>
  </div>
  <a class="btn" href="shop.html">Explore the Fragrances →</a></div>
  <div class="sigs">{sig}</div>
</section>

<section class="care-h t-apple" id="care" aria-labelledby="h-care">
  <div class="ch-stick">
    <div class="ch-bg"><img src="assets/img/care-bg.jpg?v={_v("assets/img/care-bg.jpg")}" alt="" loading="lazy"></div>
    <div class="ch-track">
      <article class="ch-p ch-intro">
        <div class="ch-tx">
          <p class="ey">05 — Product care · Make every scent last</p>
          <h2 class="sr h2" id="h-care">Quality in Every Detail.</h2>
          <p class="sub">A few simple steps can help you get the most out of your SOLASCENT diffuser and enjoy its fragrance throughout your space.</p>
          <p class="ch-hint" aria-hidden="true">Scroll to explore <span>&rarr;</span></p>
        </div>
      </article>
      {care}
    </div>
    <div class="ch-ui" aria-hidden="true"><span class="ch-count">01 / 04</span><div class="ch-bar"><i></i></div></div>
  </div>
</section>

<section class="band t-light" aria-labelledby="h-real">
  <p class="ey">06 — Client reviews</p>
  <h2 class="sr h2" id="h-real" style="margin-top:14px">Where Fragrance Finds Its Place.</h2>
  <p class="sub">Explore the fragrances people love and discover the next addition to your space.</p>
  <div class="revs" id="revs">{reviews}</div>
  <p class="rev-cta"><button class="btn" type="button" data-reviews-toggle aria-expanded="false" aria-controls="revs">Read more</button></p>
</section>

<section class="closing t-dark" aria-labelledby="h-close">
  <div class="cbg"><img src="assets/img/closing-bg.jpg?v={_v("assets/img/closing-bg.jpg")}" alt="A Solascent Cherry Mongolia reed diffuser on a stone beside white orchids and draped champagne satin" loading="lazy"></div>
  <h2 class="sr" id="h-close">Make Yourself at Home.</h2>
  <p class="l1">Your space. Your rituals. Your atmosphere.</p>
  <p class="l2">Find the scent that makes it yours.</p>
  <a class="btn" href="shop.html">Shop Now →</a>
</section>
</main>
'''
    return (head("SOLASCENT — Every Space Has a Soul. Give It a Scent.",
                 "Thoughtfully crafted home fragrances and diffusers designed to transform your atmosphere. Ancient Amber, Mon Cherry and Apple Pine reed diffusers.", "t-dark home")
            + header("Home") + body + footer() + DRAWER + scripts())

NOTES = {"ancient-amber": "Saffron · Bergamot · Amber · Cedarwood · Vanilla", "mon-cherry": "Cherry · Magnolia · Rose · Musk · Amber", "apple-pine": "Green Apple · Cinnamon · Pine · Cedarwood · Musk"}

# product pages whose top section uses a full-screen scene photo and the collection name as title
LH_SCENE = {"ancient-amber": dict(title="Sacred Amber", img="ancient-amber-banner.jpg", w=1672, h=941, center=True, mid=True, tm=5.35, tv="15vw",
                                  alt="Close-up of polished amber stones in deep orange, red and honey tones"),
            "mon-cherry": dict(title="The Secret Garden", img="mon-cherry-poppies.jpg", w=1672, h=941, center=True, mid=True, tm=4.15, tv="11.8vw",
                               alt="Red and pink poppies on a misty shore at dusk", no_gallery=True,
                               buy_img="mon-cherry-hero.jpg", buy_alt="Mon Cherry reed diffuser wrapped in twisting driftwood with white orchids"),
            "apple-pine": dict(title="Root &amp; Ripe", img="apple-pine-banner.jpg", w=1920, h=1000, center=True, mid=True, tm=6.5, tv="16vw",
                               alt="Close-up of dark carved wood with glowing golden resin running through the grain")}

# Collection page copy, from "SolaScent Inner Pages.docx"
CARE_STEPS_SHARED = [
    ("Set it up", "Remove the stopper, insert the reeds and allow them to absorb the fragrance for 5–6 hours."),
    ("Let it flow", "Place your diffuser in a suitable area where air can circulate naturally."),
    ("Refresh", "Turn the reeds periodically."),
    ("Handle with care", "Keep away from direct sunlight, heat and flames. Avoid contact with skin and eyes. Keep out of reach of children and pets. Do not ingest."),
]
PAGES = {
    "mon-cherry": dict(
        coll="The Secret Garden",
        hero=["There’s More", "Beneath the Surface."], tm=4.4, tv="10.4vw",
        sub="A playful world of luscious fruits and delicate florals, where unexpected notes come together to create something beautifully distinctive.",
        story="A Little Unexpected. A Little Enchanting.",
        quote="A bowl of ripe cherries. Flowers picked along the way. The sweetness of a moment that feels entirely your own.",
        body=["The Secret Garden is an invitation to explore the unexpected. A playful meeting of juicy fruits and delicate florals, with a romantic character that lingers."],
        character="Floral. Fruity. Luminous.",
        traits=[("Floral", "Delicate petals with a graceful presence."), ("Fruity", "Juicy, expressive and full of character."), ("Luminous", "Bright notes that bring a sense of lightness to your space.")],
        desc="A playful expression of fruity florals and modern romance. Ripe cherry meets luminous florals, settling into a warm, comforting finish.",
        notes=[("Top", "Cherry · Citrus"), ("Heart", "Magnolia · Rose"), ("Base", "Musk · Amber")],
        real=None, others=["apple-pine", "ancient-amber"]),
    "apple-pine": dict(
        coll="Root &amp; Ripe",
        hero=["Fresh From the Orchard.", "Warm to the Core."], tm=4.0, tv="8.8vw",
        sub="Juicy fruits, aromatic spices and grounding woods, balanced for the way you live.",
        story="Some Warmth Starts With Something Fresh.",
        quote="A bowl of fruit on the counter. Spice in the air. Friends who stay longer than planned.",
        body=["Root &amp; Ripe brings crisp and cosy together. Lively at first. Grounded all the way through."],
        character="Fruity. Spiced. Woody.",
        traits=[("Fruity", "Crisp, bright, just picked."), ("Spiced", "A gentle kick of warmth."), ("Woody", "Deep roots that hold it all together.")],
        desc="Crisp orchard fruit meets aromatic spices and evergreen woods. A lively opening of green apple and cinnamon settles into a fresh, grounding blend of woods.",
        notes=[("Top", "Green Apple · Cinnamon"), ("Heart", "Pine · Eucalyptus"), ("Base", "Cedarwood · Musk")],
        real=("Where Root &amp; Ripe Finds Its Place.", "See how Root &amp; Ripe brings freshness and warmth into real homes and everyday moments."),
        others=["mon-cherry", "ancient-amber"]),
    "ancient-amber": dict(
        coll="Sacred Amber",
        hero=["Let the Evening Linger."], tm=3.3, tv="8vw",
        sub="Rich amber, warm spices and sensual woods for an atmosphere that stays.",
        story="Some Moments Ask You to Slow Down.",
        quote="Dimmed lights. A favourite chair. The quiet after a long day.",
        body=["Sacred Amber is an exploration of depth. Warm, velvety and made to be felt long after you notice it."],
        character="Warm. Spiced. Resinous.",
        traits=[("Warm", "A golden glow around the room."), ("Spiced", "Richness with an edge."), ("Resinous", "Deep, smooth and enveloping.")],
        desc="A rich, velvety blend of amber, spices and sensual woods. Saffron and bergamot introduce the fragrance before warm amber and cedarwood settle into a soft finish of musk and vanilla.",
        notes=[("Top", "Saffron · Bergamot"), ("Heart", "Amber · Cedarwood"), ("Base", "Musk · Vanilla")],
        real=("Where Sacred Amber Finds Its Place.", "Discover the spaces, rituals and moments that make Sacred Amber part of everyday life."),
        others=["mon-cherry", "apple-pine"]),
}

def _icon(body):
    return (f'<svg class="ch-ic" viewBox="0 0 48 48" fill="none" stroke="currentColor" stroke-width="1.4" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{body}</svg>')

ICONS = {
    "Warm": _icon('<path d="M10 32a14 14 0 0 1 28 0"/><path d="M5 32h38M11 38h26M24 7v6M8.5 15l4.2 4.2M39.5 15l-4.2 4.2"/>'),
    "Spiced": _icon('<path d="M24 5l4 14 13-7-7 13 9 6-13 1 1 12-7-9-7 9 1-12-13-1 9-6-7-13 13 7z"/><circle cx="24" cy="24" r="3"/>'),
    "Resinous": _icon('<path d="M24 5c7 10 13 17 13 25a13 13 0 0 1-26 0c0-8 6-15 13-25z"/><path d="M17.5 31a6.5 6.5 0 0 0 5 6"/>'),
}
ICONS.update({
    "Floral": _icon('<circle cx="24" cy="24" r="4"/><path d="M24 20c-6-4-6-13 0-15 6 2 6 11 0 15zM28 23c3-7 12-8 15-3-1 6-10 8-15 3zM27 28c7 2 10 10 6 15-6 1-10-7-6-15zM21 28c4 8 0 16-6 15-4-5-1-13 6-15zM20 23c-5 5-14 3-15-3 3-5 12-4 15 3z"/>'),
    "Fruity": _icon('<circle cx="15" cy="33" r="8"/><circle cx="33" cy="35" r="8"/><path d="M15 25c1-9 7-16 17-19M33 27c-1-8-2-15-1-21M32 6c5-1 9 1 11 5-5 2-9 0-11-5z"/>'),
    "Luminous": _icon('<circle cx="24" cy="24" r="8"/><path d="M24 5v7M24 36v7M5 24h7M36 24h7M10.5 10.5l5 5M32.5 32.5l5 5M37.5 10.5l-5 5M15.5 32.5l-5 5"/>'),
    "Woody": _icon('<circle cx="24" cy="24" r="18"/><circle cx="24" cy="24" r="11"/><circle cx="24" cy="24" r="4"/><path d="M33 33l5 5"/>'),
})
# character photos kept zoomed out: taller section and a gentler parallax, so less enlargement is needed
CHAR_SOFT = {"mon-cherry", "apple-pine"}

CHAR_BG = {"apple-pine": ("char-apple-pine.jpg", "Apple Pine diffuser on a round wooden table in a sunlit room with blinds and a plant"), "mon-cherry": ("char-mon-cherry.jpg", "Mon Cherry diffuser with pink roses and a letter on a polished wooden table"), "ancient-amber": ("sacred-amber-character.jpg", "A woman relaxing in a sunlit room beside a reed diffuser")}

# pages whose "Meet the fragrance" section is centred, with one photo card per note layer
NOTE_CARD_PAGES = set(ORDER)

def note_cards(slug, notes):
    out = ""
    for layer, value in notes:
        img = f"assets/img/note-{slug}-{layer.lower()}.jpg"
        # the photo is used as soon as the file exists; until then a placeholder holds its space
        if os.path.exists(os.path.join(OUT, img)):
            media = f'<img src="{img}?v={_v(img)}" alt="{value}" loading="lazy">'
        else:
            media = f'<span class="nc-wait">{layer} photo to come</span>'
        out += f'<figure class="nc"><div class="nc-im">{media}</div><figcaption><p class="ey">{layer}</p><p class="sr">{value}</p></figcaption></figure>'
    return f'<div class="ncards">{out}</div>'

# pages with the centred four-card gallery: tall, two stacked, tall
GALLERY_PAGES = {"ancient-amber": "Sacred Amber, in Detail.", "mon-cherry": "The Secret Garden, in Detail.", "apple-pine": "Root &amp; Ripe, in Detail."}

def gallery_cards(slug, name, theme):
    cards = [("Bottle · front view", f"assets/img/{slug}.jpg"), ("Box, bottle and reeds", None),
             ("Styled in the home", None), ("Diffuser beside its box", None)]
    out = ""
    for i, (label, fallback) in enumerate(cards, 1):
        own = f"assets/img/gallery-{slug}-{i}.jpg"
        # a supplied gallery photo wins; card 1 falls back to the bottle shot, the rest wait for photography
        img = own if os.path.exists(os.path.join(OUT, own)) else fallback
        if img:
            out += f'<figure class="gc"><img src="{img}?v={_v(img)}" alt="{name}: {label}" loading="lazy"></figure>'
        else:
            out += f'<figure class="gc gc-wait" role="img" aria-label="{label} (photography to come)"><span>{label}</span></figure>'
    return f'''<section class="band alt gal" aria-labelledby="gallery"><p class="ey">Gallery</p>
  <h2 class="sr h2" id="gallery" style="margin-top:14px">{GALLERY_PAGES[slug]}</h2>
  <div class="gcards">{out}</div></section>'''

# pages with the shorter shop block: dark studio bottle shot and the name on one line
# pages whose hero text is smaller and sits in the exact middle of the banner
HERO_MIDDLE = set(ORDER)

BUY_COMPACT = {
    "ancient-amber": dict(buy_img="ancient-amber-buy.jpg", buy_alt="Ancient Amber diffuser bottle on a dark backdrop with a warm glow"),
    "mon-cherry": dict(buy_img="mon-cherry-hero.jpg", buy_alt="Mon Cherry reed diffuser wrapped in twisting driftwood with white orchids"),
    "apple-pine": dict(buy_img="sig-product-apple-pine.jpg", buy_alt="Apple Pine diffuser bottle on a dark backdrop with a warm glow"),
}
# a dedicated shop photo, once supplied as <slug>-buy.jpg, replaces the stand-in above
for _slug, _buy in BUY_COMPACT.items():
    if os.path.exists(os.path.join(OUT, f"assets/img/{_slug}-buy.jpg")):
        _buy["buy_img"] = f"{_slug}-buy.jpg"

# pages whose product care section is centred, with the steps as a connected timeline
CARE_TIMELINE = set(ORDER)
# care background photos that drift gently on scroll
CARE_PARALLAX = {"mon-cherry"}
CARE_PHOTO = {"apple-pine": ("care-bg-apple-pine.jpg", "Apple Pine diffuser on a round glass-topped table by a linen curtain"), "mon-cherry": ("care-bg-mon-cherry.jpg", "A diffuser on a stone side table in a quiet living room"), "ancient-amber": ("care-bg-ancient-amber.jpg", "A woman reading in an armchair beside a reed diffuser")}

# PLACEHOLDER REVIEWS: dummy content for layout only. Replace with real customer reviews before launch.
SPACE_REVIEWS = {"apple-pine": [
    ("Omar S.", "OS", "Crisp apple with a cosy, spiced finish. The bottle looks as good on the shelf as it smells."),
    ("Karim T.", "KT", "It reminds me of autumn evenings at home. Easy to set up and it spreads nicely through the room."),
    ("Dina F.", "DF", "Fresh at first, then warm. It suits the kitchen and dining table perfectly."),
], "ancient-amber": [
    ("Amina K.", "AK", "Warm and rich without ever being overpowering. Guests ask about the scent every time they visit."),
    ("Nour H.", "NH", "Exactly the atmosphere I wanted for my study. Calm, grounded and elegant."),
    ("Hana R.", "HR", "The living room feels settled in the evenings now, and the bottle sits beautifully on the table."),
]}

def spaces_section(slug, product, heading, text):
    revs = "".join(f'''<figure class="rev-card"><span class="avatar" aria-hidden="true"><b>{ini}</b></span><figcaption class="who">{name}</figcaption><span class="ey">Bought · {product}</span>
    <p class="stars" aria-label="5 out of 5 stars">★★★★★</p><blockquote>{quote}</blockquote></figure>''' for name, ini, quote in SPACE_REVIEWS[slug])
    return f'''<section class="band alt spaces" aria-labelledby="real"><p class="ey">06 — Real spaces</p><h2 class="sr h2" id="real" style="margin-top:14px">{heading}</h2>
  <p class="sub">{text}</p><div class="revs">{revs}</div></section>'''

# pages whose "Explore other worlds" uses the home page signature cards, centred
EXPLORE_SIG = set(ORDER)

def page_fragrance(slug):
    f = F[slug]; c = PAGES[slug]; sc = LH_SCENE[slug]; coll = c["coll"]
    title = "".join(f'<span class="ln">{line}</span>' for line in c["hero"])
    hero_cls = " lh-middle" if slug in HERO_MIDDLE else ""
    hero = (f'<section class="lh lh-scene lh-center lh-mid lh-copy{hero_cls}" style="--tm:{c["tm"]};--tv:{c["tv"]}" aria-labelledby="h1">\n'
            f'  <div class="tx"><p class="ey lh-coll">{coll}</p><h1 class="sr" id="h1">{title}</h1>\n'
            f'    <div class="lh-sub"><p>{c["sub"]}</p>\n'
            f'    <div class="cta"><a class="btn" href="#story">Discover {coll} ↓</a></div></div></div>\n'
            f'  <div class="pl lh-ph"><img src="assets/img/{sc["img"]}?v={_v("assets/img/" + sc["img"])}" alt="{sc["alt"]}" width="{sc.get("w", 1200)}" height="{sc.get("h", 1607)}" fetchpriority="high"></div>\n'
            f'</section>')
    carded = slug in NOTE_CARD_PAGES
    meet_cls = " meet-center" if carded else ""
    notes_block = (note_cards(slug, c["notes"]) if carded else
                   '<div class="tl" aria-hidden="true"><i></i><b style="left:0"></b><b style="left:50%"></b><b style="right:0"></b></div>'
                   + '<div class="notes">' + "".join(f'<div><p class="ey">{n}</p><p class="sr">{v}</p></div>' for n, v in c["notes"]) + '</div>')
    body_ps = "".join(f"<p>{t}</p>" for t in c["body"])
    bg = CHAR_BG.get(slug)
    if not bg and os.path.exists(os.path.join(OUT, f"assets/img/char-{slug}.jpg")):
        bg = (f"char-{slug}.jpg", f'{coll} at home')
    traits = "".join(f'<div>{ICONS.get(t, "")}<h3 class="sr">{t}</h3><p>{d}</p></div>' for t, d in c["traits"])
    char_cls = " chars-photo" if bg else " chars-photo chars-plain"
    soft = slug in CHAR_SOFT
    if soft:
        char_cls += " chars-soft"
    char_bg = (f'<div class="cbg pbg"><img src="assets/img/{bg[0]}?v={_v("assets/img/" + bg[0])}" alt="{bg[1]}" width="1672" height="941" loading="lazy"></div>'
               if bg else "")
    notes = "".join(f'<div><p class="ey">{n}</p><p class="sr">{v}</p></div>' for n, v in c["notes"])
    steps = "".join(f'<div><div class="nu" aria-hidden="true">0{i}</div><h3>{t}</h3><p>{d}</p></div>' for i, (t, d) in enumerate(CARE_STEPS_SHARED, 1))
    tiles = "".join(f'<div class="tile ph2" role="img" aria-label="{lb} (photography to come)"><svg viewBox="0 0 60 30" fill="none" stroke="#fff" stroke-width="1" aria-hidden="true"><path d="M30 28V12M30 28 14 10M30 28 46 10M30 28 4 18M30 28 56 18"/></svg><span class="lb">{lb}</span></div>'
                    for lb in ["Packaging · box and label", "Reed detail · macro", "Styled in the home", "Label material · " + f["note"]])
    gallery = "" if sc.get("no_gallery") else f'''<section class="band alt" aria-labelledby="gallery"><p class="ey" id="gallery">Gallery</p>
  <div class="bento"><div class="tile big pl {f["theme"]}"><img src="assets/img/{slug}.jpg" alt="{f["name"]} bottle, front view" loading="lazy"><span class="lb" style="color:#0B0B0A">Bottle · front view</span></div>{tiles}</div></section>'''
    if slug in GALLERY_PAGES:
        gallery = gallery_cards(slug, f["name"], f["theme"])
    care_cls = " care-line" if slug in CARE_TIMELINE else ""
    care_bg = ""
    photo = CARE_PHOTO.get(slug)
    if not photo and os.path.exists(os.path.join(OUT, f"assets/img/care-bg-{slug}.jpg")):
        photo = (f"care-bg-{slug}.jpg", f'{coll} at home')
    if photo:
        src, alt = photo
        care_cls += " care-pic"
        care_bg = f'<div class="cbg care-photo{" pbg" if slug in CARE_PARALLAX else ""}"><img src="assets/img/{src}?v={_v("assets/img/" + src)}" alt="{alt}" width="1672" height="941" loading="lazy"></div>'
    care_attr = ' data-parallax="0.08"' if slug in CARE_PARALLAX and photo else ""
    buy_cls = " buy-compact" if slug in BUY_COMPACT else ""
    rassure = "" if slug in BUY_COMPACT else f'<div class="rassure"><span>{ph("Shipping")}</span><span>{ph("Returns")}</span><span>{ph("Secure payment")}</span></div>'
    sc = dict(sc, **BUY_COMPACT.get(slug, {}))
    if slug in BUY_COMPACT:
        options = "".join(f"<option>{n}</option>" for n in range(1, 11))
        buy_row = (f'<div class="bagrow"><label for="qtysel">Qty:</label><span class="qsel"><select id="qtysel">{options}</select></span>'
                   f'<button class="btn bag" type="button" data-add="{slug}">Add to Cart {CART_SVG}</button></div>')
    else:
        buy_row = ('''<div><p class="ey" style="margin-bottom:10px">Quantity</p><div class="qty"><button type="button" data-step="-1" aria-label="Decrease quantity">−</button><input type="text" inputmode="numeric" value="1" aria-label="Quantity" readonly><button type="button" data-step="1" aria-label="Increase quantity">+</button></div></div>
    ''' + f'<button class="btn full" type="button" data-add="{slug}">Add to Cart</button>')
    buy_media = (f'<div class="pl buy-ph"><img src="assets/img/{sc["buy_img"]}?v={_v("assets/img/" + sc["buy_img"])}" alt="{sc["buy_alt"]}" width="1200" height="1607" loading="lazy"></div>'
                 if sc.get("buy_img") else plinth(slug))
    # customer content: placeholders only until real reviews and photos are supplied
    real = ""
    if c["real"]:
        h, t = c["real"]
        ugc = "".join(f'<div class="tile ph2 t-dark" role="img" aria-label="{lb} (to come)"><span class="lb">{lb}</span></div>' for lb in ["Customer photo", "Video · real home", "Customer photo", "Social mention"])
        revs = "".join(f'<figure class="rev-card"><blockquote>{ph("Customer review and rating to come")}</blockquote><figcaption class="ey">{ph("Customer name")}</figcaption></figure>' for _ in range(3))
        real = f'''<section class="band alt" aria-labelledby="real"><p class="ey">06 — Real spaces</p><h2 class="sr h2" id="real" style="margin-top:14px">{h}</h2>
  <p class="sub">{t}</p><div class="ugc">{ugc}</div><div class="revs">{revs}</div>
  <p style="margin-top:40px"><a class="btn" href="index.html#h-real">Explore Customer Experiences →</a></p></section>'''
    if c["real"] and slug in SPACE_REVIEWS:
        real = spaces_section(slug, f["name"], *c["real"])
    cards = "".join(f'''<a class="xc {F[s]["theme"]}" href="{s}.html"><div class="t"><p class="ey">{F[s]["name"]}</p><p class="sr">{F[s]["tag"]}</p><p style="font-size:14px;opacity:.8">{F[s]["mood"]}</p><span class="btn sm">Explore →</span></div>{plinth(s)}</a>''' for s in c["others"])
    explore_cls, explore_grid = "", "xcol"
    if slug in EXPLORE_SIG:
        cards = "".join(sig_card(o) for o in c["others"])
        explore_cls, explore_grid = " explore-sig", "sigs sig-two"
    body = f'''<main id="main">
{hero}
<section class="band alt story-band fstory" id="story" aria-labelledby="h-fstory">
  <div class="sb-stick">
    <p class="ey">02 — Collection story</p>
    <div class="story"><h2 class="sr" id="h-fstory" data-scrub>{c["story"]}</h2>
      <div class="bd"><p class="q">{c["quote"]}</p>{body_ps}</div></div>
  </div>
</section>
<section class="band chars{char_cls}"{(' data-parallax="0.05"' if soft else " data-parallax") if bg else ""} aria-labelledby="character">{char_bg}<p class="ey">03 — The character</p><h2 class="sr h2" id="character" style="margin-top:14px">{c["character"]}</h2>
  <div class="notes">{traits}</div></section>
<section class="band alt meet{meet_cls}" aria-labelledby="meet"><p class="ey">04 — Meet the fragrance</p><h2 class="sr h2" id="meet" style="margin-top:14px">Meet {f["name"]}.</h2>
  <p class="sub">{c["desc"]}</p>
  <p class="ey" style="margin-top:44px">Fragrance notes</p>
  {notes_block}
  <p style="margin-top:44px"><a class="btn" href="#shop">Discover {f["name"]} ↓</a></p></section>
{gallery}
<section class="buy{buy_cls}" id="shop" aria-labelledby="buyh" data-buy>
  {buy_media}
  <div class="info"><p class="ey">Shop · {coll}</p><h2 class="sr" id="buyh">{f["name"]}</h2>
    <p class="price" data-price="{slug}">{ph("Price")}</p>
    <p style="font-size:15px"><b>Size</b> &nbsp; 120 ml / 4.06 fl. oz. <span style="opacity:.55">· one size</span></p>
    {buy_row}
    {rassure}</div>
</section>
<section class="band{care_cls}"{care_attr} aria-labelledby="how">{care_bg}<p class="ey">05 — Product care</p><h2 class="sr h2" id="how" style="margin-top:14px">Make Every Scent Last.</h2>
  <p class="sub">A little care helps you enjoy your fragrance and make the most of every moment.</p><div class="steps four">{steps}</div>
  <p style="margin-top:44px"><a class="btn" href="index.html#care">View the Product Care Guide →</a></p></section>
{real}
<section class="band{explore_cls}" aria-labelledby="explore"><p class="ey">07 — Explore other worlds</p><h2 class="sr h2" id="explore" style="margin-top:14px">Another World Is Waiting.</h2>
  <p class="sub">Discover the other SOLASCENT collections.</p><div class="{explore_grid}">{cards}</div>
  <p style="margin-top:44px"><a class="btn" href="index.html#collections">Explore the Collections →</a></p></section>
</main>
<div class="buybar" id="buybar" aria-label="Quick add"><div><p class="ey">{coll} · 120 ML</p><p class="sr">{f["name"]}</p></div>
  <div class="r"><span data-price="{slug}">{ph("Price")}</span><button class="btn" type="button" data-add="{slug}">Add to Cart</button></div></div>
'''
    return (head(f'{coll} — {f["name"]} Reed Diffuser | Solascent', c["sub"], f["theme"], f"assets/img/{slug}.jpg")
            + header(f["name"], f["theme"] == "t-cherry") + body + footer() + DRAWER + scripts())

def page_shop():
    cards = ""
    for s in ORDER:
        f = F[s]
        cards += f'''<article class="pc {f["theme"]}" style="--bg:transparent">
  <a class="pl" href="{s}.html" aria-label="View {f["name"]}"><img src="assets/img/{s}.jpg" alt="{f["name"]} reed diffuser" loading="lazy"><i class="glow"></i></a>
  <div class="mt"><p class="ey" style="color:var(--fg)">{f["tag"]}</p><h2 class="nm"><a href="{s}.html" style="color:#0B0B0A">{f["name"]}</a></h2><p style="opacity:.7">{f["mood"]}</p>
  <div class="rw"><span>120 ml</span><span data-price="{s}">{ph("Price")}</span></div></div>
  <div class="acts"><button class="btn full" type="button" data-add="{s}">Add to Cart</button><a class="btn ol full sm" href="{s}.html">View {f["name"]}</a></div>
</article>
'''
    body = f'''<main id="main" class="t-light">
<section class="sh"><p class="ey" style="color:#85692a">The collection</p><h1 class="sr">Shop All Diffusers</h1><p>{ph("One supporting line")} &nbsp;·&nbsp; 3 fragrances</p></section>
<section class="pg" aria-label="Products">{cards}</section>
<div class="reas"><span>{ph("Shipping")}</span><span>{ph("Returns")}</span><span>{ph("Secure payment")}</span></div>
</main>
'''
    return head("Shop All Diffusers | Solascent", "Shop Solascent premium reed diffusers: Ancient Amber, Mon Cherry and Apple Pine.", "t-dark") + header("Shop") + body + footer() + DRAWER + scripts()

def page_contact():
    body = f'''<main id="main">
<div class="ct" id="contactWrap">
  <section class="fm t-light" aria-labelledby="h1"><p class="ey" style="color:#85692a">Contact Us</p><h1 class="sr" id="h1">We’d love to hear from you</h1>
    <p style="margin-top:20px;font-size:18px;opacity:.75">{ph("One line: questions about scents, orders or gifting")}</p>
    <form id="contactForm" novalidate>
      <div class="fld"><label for="name">Name</label><input id="name" name="name" type="text" autocomplete="name" placeholder="Your name" required><span class="err" role="alert"></span></div>
      <div class="fld"><label for="email">Email</label><input id="email" name="email" type="email" autocomplete="email" placeholder="you@example.com" required><span class="err" role="alert"></span></div>
      <div class="fld"><label for="message">Message</label><textarea id="message" name="message" placeholder="How can we help?" required></textarea><span class="err" role="alert"></span></div>
      <p class="err" id="formErr" role="alert" style="color:#a3261f;margin-top:10px"></p>
      <div style="margin-top:26px"><button class="btn" type="submit">Send Message →</button></div>
      <p style="margin-top:12px;font-size:12px;opacity:.7">{ph("Privacy line")}</p>
    </form>
    <div class="form-ok" role="status"><p class="ey">Message received</p><p class="sr" style="margin:12px 0 18px">Thank you.</p><p>We’ll be in touch soon.</p>
      <p id="demoNote" style="display:none;margin-top:12px;font-size:12px;opacity:.7">Demo mode: this message was not sent. Set <code>formEndpoint</code> in js/config.js.</p>
      <p style="margin-top:24px"><a class="btn" href="shop.html">Back to Shop</a></p></div>
  </section>
  <aside class="sd"><p class="ey" style="color:#dfbe6b">Reach us</p><p class="sr" style="font-size:clamp(36px,4vw,56px)">Other ways to talk</p>
    <div><p class="ey">Email</p><p style="margin-top:6px">{ph("email TBC")}</p></div>
    <div><p class="ey">Phone / WhatsApp</p><p style="margin-top:6px">{ph("number TBC")}</p></div>
    <div><p class="ey">Response time</p><p style="margin-top:6px">{ph("TBC")}</p></div>
    <div><p class="ey" style="margin-bottom:12px">Follow</p><div class="soc"><span>Instagram</span><span>TikTok</span><span>{ph("other")}</span></div></div></aside>
</div>
</main>
'''
    return head("Contact Us | Solascent", "Contact Solascent with questions about scents, orders or gifting.", "t-dark") + header("Contact Us") + body + footer() + DRAWER + scripts()

LEGAL = {
    "privacy": dict(title="Privacy Policy", file="privacy.html", desc="How Solascent collects, uses and protects your personal information.",
        sections=[
            ("Information we collect", "Which details you give us (name, email, address, order history) and what we collect automatically (device, cookies)."),
            ("How we use your information", "Processing orders, customer support, newsletters you opt in to, and improving the website."),
            ("Cookies and analytics", "Which cookies the site uses and how visitors can manage them."),
            ("Sharing your information", "Which providers receive data (payments, delivery, email) and why."),
            ("Your rights and choices", "How to access, correct or delete your data and how to unsubscribe from emails."),
            ("Contact us", "Who to contact about privacy questions."),
        ]),
    "policy": dict(title="Store Policy", file="policy.html", desc="Shipping, returns and terms for Solascent orders.",
        sections=[
            ("Shipping", "Delivery areas, delivery times and costs."),
            ("Returns and refunds", "What can be returned, the time window and how refunds are issued."),
            ("Damaged or incorrect items", "How to report a problem with an order and how we resolve it."),
            ("Product care and safety", "Safe use of reed diffusers, as in the Product Care guide."),
            ("Terms of use", "Terms for using the website and placing orders."),
        ]),
}

def page_legal(key):
    d = LEGAL[key]
    ca = lambda on: ' aria-current="page"' if on else ""
    tabs = "".join(f'<a href="{v["file"]}"{ca(k == key)}>{v["title"]}</a>' for k, v in LEGAL.items())
    secs = "".join(f'<section class="lg-sec"><h2 class="sr">{i+1:02d}. {t}</h2><p>{ph(b)}</p></section>' for i, (t, b) in enumerate(d["sections"]))
    body = f'''<main id="main">
<section class="band t-light legal" aria-labelledby="h1">
  <nav class="legal-tabs" aria-label="Legal pages">{tabs}</nav>
  <p class="ey" style="margin-top:44px">Legal</p>
  <h1 class="sr" id="h1" style="margin-top:12px">{d["title"]}</h1>
  <p class="sub">Last updated: {ph("date")}</p>
  <p class="lg-note">Draft structure only. Replace the placeholder text in each section with your approved legal wording before launch.</p>
  <div class="lg-body">{secs}</div>
  <p style="margin-top:50px"><a class="btn" href="contact.html">Questions? Contact us →</a></p>
</section>
</main>
'''
    return head(d["title"] + " | Solascent", d["desc"], "t-dark") + header("") + body + footer() + DRAWER + scripts()

def page_about():
    body = f'''<main id="main">
<section class="band t-light" aria-labelledby="h1">
  <p class="ey">About Solascent</p>
  <h1 class="sr h2" id="h1" style="margin-top:14px">Some Places Stay With You. Some Scents Make Them.</h1>
  <div class="story" style="margin-top:50px"><div><p class="q">A familiar room. A quiet morning. A moment you wish could last a little longer.</p></div>
    <div class="bd"><p>We believe scent has the power to turn ordinary spaces into personal experiences. Through the art of fragrance, we bring atmosphere, emotion, and everyday rituals together.</p>
    <p>{ph("More about the brand to come: founders, craft, materials")}</p><p><a class="btn" href="shop.html">Shop All Diffusers →</a></p></div></div>
</section>
</main>
'''
    return head("About Us | Solascent", "Some places stay with you. Some scents make them. The story behind Solascent home fragrances.", "t-dark") + header("About Us") + body + footer() + DRAWER + scripts()

pages = {"about.html": page_about(), "privacy.html": page_legal("privacy"), "policy.html": page_legal("policy"), "index.html": page_home(), "shop.html": page_shop(), "contact.html": page_contact()}
for s in ORDER: pages[f"{s}.html"] = page_fragrance(s)
for name, html in pages.items():
    with open(os.path.join(OUT, name), "w", encoding="utf-8") as fh: fh.write(html)
    print("wrote", name, len(html)//1024, "KB")
