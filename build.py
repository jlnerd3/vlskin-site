#!/usr/bin/env python3
"""Builds the VL Skin static site into ./publish"""
import json, html, os

SQ = "https://book.squareup.com/appointments/bj9b3g5pm6ix2a/location/LF4TMKNX3GC0X/services"
BOOK = SQ
IG = "https://www.instagram.com/vlskin.la/"
ADDR1, ADDR2 = "13542 Ventura Blvd (Room 5)", "Sherman Oaks, CA 91423"
MAPS = "https://www.google.com/maps/search/?api=1&query=13542+Ventura+Blvd+Sherman+Oaks+CA+91423"
PHONE, PHONE_HREF = "(323) 791-2141", "tel:+13237912141"
EMAIL = "vlskin.la@gmail.com"
DESC = ("Customized facials in Sherman Oaks by licensed esthetician Vanessa. Every visit starts with a "
        "skin analysis and a plan for your skin. First facial $99. Book online.")
ARR = '<span class="arr" aria-hidden="true">→</span>'

REVIEWS = [
 ("Jennaway G.", "My skin is glowing. Vanessa is very thorough when doing her skin analysis and chooses products accordingly. She is so warm and welcoming. Can’t wait to get another facial from her."),
 ("Isabella M.", "Vanessa was so gentle and kind throughout the whole facial. She made me feel really comfortable and took the time to explain what she was doing and what my skin needed. My skin felt super refreshed, hydrated, and glowing afterward. Such a relaxing experience and you can tell she genuinely cares about her clients. Highly recommend."),
 ("Chloe M.", "Vanessa is very gentle and knowledgeable. She assessed my skin and let me know what I needed to focus on to improve it. She has a very soft calming voice that makes it easy to relax (and maybe fall asleep) while she’s taking care of your skin. She explained everything she was doing before she did it and my skin was glowing for 3 days straight, I didn’t want to wear make up. I highly recommend Vanessa for all your skincare needs!"),
 ("Patricia Z.", "I’ve done two Hydrafacials and my skin looks amazing. It’s smoother, brighter, and just super glowy. I honestly didn’t expect such a big difference, but my face looks so fresh and clean now. I’m really happy with the results."),
 ("Katerina S.", "I had an amazing facial with Vanessa! She made me feel so comfortable, and the whole process was incredibly relaxing. My skin felt so clean, smooth, healthy, noticeably brighter afterward and had a real glow. I can’t wait to come back. Highly recommend."),
 ("Rachel B.", "Vanessa is INCREDIBLE. I’ve been searching for years to find an esthetician in the valley who cares for skin on a custom level. Incredibly soft hands, intentional with every step, informative and professional. Haven’t had my face glow like this in years. Can not recommend enough and look forward to coming back soon!"),
 ("Phae A.", "Absolutely LOVING and living for my skin now! Vanessa is so lovely, and explained every product with so much detail. I felt so confident about the ingredients going on my skin during my facial and was so pleased with the results. Even her aftercare is impeccable, she’s the most knowledgeable Estetician I’ve come across. Thank you Vanessa for accommodating me, even with the little extra issues I had that needed attention—you knocked it out the park!"),
]

SERVICES = [
 ("First-Time Client Special", "1 hr 5 min · New clients", "The place to start: a skin analysis and a customized facial with one add-on.", "$99", "Start here"),
 ("Essential Facial", "45 min", "A focused refresh when time is short. Double cleanse, exfoliation, extractions as needed and finishing products.", "$100", None),
 ("Signature Facial", "1 hr", "Vanessa's core facial, built around your skin that day. Extractions as needed, a treatment mask and LED light therapy.", "$110", None),
 ("Nano Infusion Facial", "1 hr 15 min", "For skin that looks tired or dull. Nano infusion with a customized vitamin C or peptide ampoule, LED therapy and a treatment mask.", "$135", None),
 ("Firming Peptide Facial", "1 hr 15 min", "An age-defying treatment: Circadia's firming peptide mask, advanced peptides and red LED light therapy.", "$145", None),
]

SQ_IDS = {'First-Time Client Special': 'DW3CXB4X5ZXCHLDQDO6XQCB6', 'Essential Facial': 'SS35KFPBONPUJAXSMQ5HYZ7Z', 'Signature Facial': 'QTALNY6LC4LELE6OKVDTRDWL', 'Nano Infusion Facial': 'RTQJVXSZYXTHTI62B6NK76A5', 'Firming Peptide Facial': 'YUYAHW3LXVG6YRKEBILPJR37'}

STEPS = [
 ("A conversation first", "Tell Vanessa about your skin: what you use, what's bothering you, what you'd like to change."),
 ("Skin analysis", "Vanessa looks closely at your skin to decide what it needs today."),
 ("Your customized facial", "Double cleanse, exfoliation, treatment mask and finishing products, plus one add-on chosen for your skin: LED light therapy, oxygen infusion, microdermabrasion or high frequency."),
 ("Your skin plan", "You leave with guidance for your routine at home and a recommendation for when to come back."),
]

def e(s): return html.escape(s, quote=False)

def ld():
    biz = {
        "@context": "https://schema.org", "@type": "BeautySalon", "name": "VL Skin",
        "description": DESC, "url": "https://vlskin.la/", "image": "https://vlskin.la/images/og.jpg",
        "telephone": "+1-323-791-2141", "email": EMAIL, "priceRange": "$99–$145",
        "address": {"@type": "PostalAddress", "streetAddress": "13542 Ventura Blvd, Room 5",
                    "addressLocality": "Sherman Oaks", "addressRegion": "CA", "postalCode": "91423", "addressCountry": "US"},
        "sameAs": [IG],
        "founder": {"@type": "Person", "name": "Vanessa", "jobTitle": "California licensed esthetician"},
        "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Facials", "itemListElement": [
            {"@type": "Offer", "price": p.strip("$"), "priceCurrency": "USD",
             "itemOffered": {"@type": "Service", "name": n, "description": d}} for n, _, d, p, _ in SERVICES]},
    }
    return '<script type="application/ld+json">' + json.dumps(biz, ensure_ascii=False) + "</script>"

def head(title, desc, path, extra=""):
    url = "https://vlskin.la" + path
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{e(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#2b2220">
<meta property="og:type" content="website">
<meta property="og:site_name" content="VL Skin">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="https://vlskin.la/images/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" sizes="64x64" href="/images/favicon.png">
<link rel="icon" type="image/png" sizes="192x192" href="/images/favicon-192.png">
<link rel="apple-touch-icon" href="/images/apple-touch-icon.png">
<link rel="preload" href="/fonts/Montserrat-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/Inter-var.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/assets/vl.css?v=9">
{extra}
<script type="speculationrules">{{"prefetch":[{{"source":"document","where":{{"href_matches":"/*"}},"eagerness":"moderate"}}]}}</script>
</head>
"""

def header(active, inner=False):
    def nav(href, label, key):
        cur = ' aria-current="page"' if key == active else ""
        return f'<a href="{href}"{cur}>{label}</a>'
    cls = "hdr inner" if inner else "hdr"
    return f"""<a class="skip" href="#main">Skip to content</a>
<header class="{cls}" id="hdr">
  <div class="wrap">
    <button class="burger" id="burger" aria-label="Open menu" aria-expanded="false" aria-controls="drawer"><span></span><span></span></button>
    <nav aria-label="Main">{nav('/', 'Home', 'home')}{nav(BOOK, 'Book your facial', 'book')}{nav('/contact', 'Contact', 'contact')}</nav>
    <a class="logo" href="/" aria-label="VL Skin home"><img class="ll" src="/images/logo-light.png" alt="VL Skin" width="640" height="203"><img class="ld" src="/images/logo-dark.png" alt="" width="640" height="203"></a>
    <div class="hdr-cta"><a class="btn" href="{BOOK}"><span class="hide-sm">Book a facial</span><span class="show-sm">Book</span></a></div>
  </div>
</header>
<div class="drawer" id="drawer" aria-hidden="true">
  <a class="big" href="/">Home</a>
  <a class="big" href="{BOOK}">Book your facial</a>
  <a class="big" href="/contact">Contact</a>
  <a class="btn btn-light drawer-book" href="{BOOK}">Book a facial {ARR}</a>
  <div class="meta">{e(ADDR1)}<br>{e(ADDR2)}<br><a href="{PHONE_HREF}">{PHONE}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></div>
</div>
"""

def footer():
    return f"""<footer class="ftr">
  <div class="wrap">
    <div class="grid">
      <div>
        <a class="logo" href="/" aria-label="VL Skin home"><img src="/images/logo-light.png" alt="VL Skin" width="640" height="203" loading="lazy"></a>
        <p class="tagline">Facials designed around your skin.</p>
      </div>
      <div>
        <h4>Visit</h4>
        <ul><li><a href="{MAPS}" rel="noopener">{e(ADDR1)}<br>{e(ADDR2)}</a></li><li>By appointment</li></ul>
      </div>
      <div>
        <h4>Contact</h4>
        <ul><li><a href="{PHONE_HREF}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><a href="{IG}" rel="noopener">Instagram</a></li></ul>
      </div>
      <div>
        <h4>Explore</h4>
        <ul><li><a href="/">Home</a></li><li><a href="/#facials">Facials &amp; pricing</a></li><li><a href="/contact">Contact</a></li><li><a href="{BOOK}">Book online</a></li></ul>
      </div>
    </div>
    <div class="base"><span>© <span id="yr">2026</span> VL Skin · Sherman Oaks, Los Angeles</span><span>California licensed esthetician</span></div>
  </div>
</footer>
<div class="mbook" id="mbook"><a class="btn btn-solid" href="{BOOK}">Book a facial · New clients $99</a></div>
<script src="/assets/vl.js?v=2" defer></script>
</body>
</html>
"""

def img(name, alt, sizes, cls="", eager=False, w=None, h=None):
    load = 'fetchpriority="high"' if eager else 'loading="lazy" decoding="async"'
    return (f'<img src="/images/{name}.webp" srcset="/images/{name}-sm.webp 900w, /images/{name}.webp 2200w" '
            f'sizes="{sizes}" alt="{html.escape(alt)}" {load}' + (f' width="{w}" height="{h}"' if w else "") + ">")

def home():
    rv = []
    for i, (n, q) in enumerate(REVIEWS):
        on = (" on" if i == 0 else "") + (" l" if len(q) > 300 else " m" if len(q) > 160 else "")
        rv.append(f'<figure class="rv{on}" aria-hidden="{"false" if i==0 else "true"}"><blockquote>{e(q)}</blockquote>'
                  f'<footer><span class="stars" aria-label="5 out of 5 stars">★★★★★</span><span><b>{e(n)}</b> · Google review</span></footer></figure>')
    bars = "".join(f'<button type="button" aria-label="Review {i+1}" class="{"on" if i==0 else ""}"></button>' for i in range(len(REVIEWS)))
    steps = "".join(f"<li><div><h3>{e(t)}</h3><p>{e(d)}</p></div></li>" for t, d in STEPS)
    svcs = ""
    for n, dur, d, p, tag in SERVICES:
        t = f'<span class="tag">{tag}</span>' if tag else ""
        sid = SQ_IDS.get(n, "")
        link = f'<a class="svc-link" href="{SQ}/{sid}" aria-label="Book {e(n)}"></a>' if sid else ""
        book = f'<span class="svc-book">Book this facial {ARR}</span>' if sid else ""
        svcs += f'<article class="svc rise"><h3>{e(n)}{t}</h3><div class="price">{p}</div><div class="dur">{e(dur)}</div><p>{e(d)}</p>{book}{link}</article>'
    return head("Facials in Sherman Oaks | VL Skin by Vanessa", DESC, "/", ld()) + "<body>\n" + header("home") + f"""
<main id="main">
  <section class="hero" aria-label="Introduction">
    <picture>
      <source media="(max-width: 700px)" srcset="/images/vlskin-dsc03254-sm.webp">
      <img src="/images/vlskin-hero.webp" alt="Vanessa giving a facial in her Sherman Oaks studio" fetchpriority="high" width="1534" height="1025">
    </picture>
    <div class="wrap">
      <div class="eyebrow">Facials in Sherman Oaks</div>
      <h1>Facials designed <em>around your skin.</em></h1>
      <p class="lede">Every appointment begins with Vanessa getting to know your skin: how it behaves, what you use on it, what you want from it. The facial follows from there.</p>
      <div class="hero-actions">
        <a class="btn btn-light" href="{BOOK}">Book an appointment {ARR}</a>
        <span class="offer"><strong>$99</strong>Introductory facial for new clients</span>
      </div>
    </div>
    <div class="scroll-cue" aria-hidden="true">Scroll</div>
  </section>

  <section class="sec approach" aria-labelledby="approach-h">
    <div class="wrap split">
      <div class="txt rise">
        <div class="eyebrow">The approach</div>
        <h2 class="h2" id="approach-h">Every face has a different story.</h2>
        <div class="body"><p class="lead">Skin changes with the season, your sleep, your week.</p><p>So nothing is decided before you arrive. Vanessa looks closely, asks questions, and builds the treatment around what your skin needs that day.</p></div>
      </div>
      <div class="pic frame rise d1">{img("vlskin-dsc05043", "Vanessa applying a treatment to a client's lips with a fine brush", "(max-width: 900px) 100vw, 50vw")}</div>
    </div>
  </section>

  <section class="sec bone visit" aria-labelledby="visit-h">
    <div class="wrap split">
      <div class="head rise">
        <div class="eyebrow">New clients</div>
        <h2 class="h2" id="visit-h">Your <em>first</em> visit.</h2>
        <div class="body"><p class="lead">Not sure which facial to choose? Start here.</p><p>The first appointment is about learning your skin, so every visit after it builds on what Vanessa finds.</p></div>
        <div class="price-card"><span class="num">$99</span><span class="what"><b>First-time client special</b>60 minutes</span></div>
        <a class="btn btn-solid" href="{BOOK}">Book your first visit {ARR}</a>
      </div>
      <div class="steps rise d1"><ol>{steps}</ol></div>
    </div>
  </section>

  <section class="sec dark reviews" aria-label="Client reviews">
    <div class="wrap">
      <div class="rv-track" id="rvTrack" aria-live="polite">{''.join(rv)}</div>
      <div class="rv-foot">
        <div class="rv-bar" id="rvBar">{bars}</div>
        <div class="rv-nav"><button type="button" id="rvPrev" aria-label="Previous review">←</button><span id="rvCount">01 / 07</span><button type="button" id="rvNext" aria-label="Next review">→</button></div>
      </div>
    </div>
  </section>

  <section class="sec vanessa" aria-labelledby="van-h">
    <div class="wrap split">
      <div class="pic frame rise">{img("vlskin-dsc04688", "Close-up of a treatment mask being brushed onto a client's skin", "(max-width: 900px) 100vw, 42vw")}</div>
      <div class="txt rise d1">
        <div class="eyebrow">Her philosophy</div>
        <h2 class="h2" id="van-h">Thoughtful care begins with <em>listening.</em></h2>
        <div class="body"><p class="lead">Vanessa explains as she works.</p><p>What she's seeing, what she's using and why. You leave understanding your skin and how to care for it, and it gets healthier visit by visit.</p></div>
      </div>
    </div>
  </section>

  <section class="sec statement bone" aria-label="Between visits">
    <div class="wrap rise">
      <div class="eyebrow">Between visits</div>
      <p class="big">The care doesn’t end when the facial does.</p>
      <div class="body" style="margin:34px auto 0;text-align:center;max-width:520px"><p>You go home knowing what to use, how to use it and when to come back, so each visit picks up where the last one left off.</p></div>
    </div>
  </section>

  <section class="sec between" aria-label="Results">
    <div class="wrap split">
      <div class="pic frame rise">{img("vlskin-dsc03300", "Portrait of Vanessa in her Sherman Oaks studio", "100vw")}</div>
      <div class="ig-band rise">
        <div class="eyebrow">On Instagram</div>
        <h2 class="h2">Healthy skin. <em>Real results.</em></h2>
        <p>Vanessa's latest work, client results and skin tips.</p>
        <a class="btn btn-line ig-btn" href="{IG}" rel="noopener"><svg class="ig-mark" viewBox="0 0 1000 1000" aria-hidden="true"><path d="M295.42,6c-53.2,2.51-89.53,11-121.29,23.48-32.87,12.81-60.73,30-88.45,57.82S40.89,143,28.17,175.92c-12.31,31.83-20.65,68.19-23,121.42S2.3,367.68,2.56,503.46,3.42,656.26,6,709.6c2.54,53.19,11,89.51,23.48,121.28,12.83,32.87,30,60.72,57.83,88.45S143,964.09,176,976.83c31.8,12.29,68.17,20.67,121.39,23s70.35,2.87,206.09,2.61,152.83-.86,206.16-3.39S799.1,988,830.88,975.58c32.87-12.86,60.74-30,88.45-57.84S964.1,862,976.81,829.06c12.32-31.8,20.69-68.17,23-121.35,2.33-53.37,2.88-70.41,2.62-206.17s-.87-152.78-3.4-206.1-11-89.53-23.47-121.32c-12.85-32.87-30-60.7-57.82-88.45S862,40.87,829.07,28.19c-31.82-12.31-68.17-20.7-121.39-23S637.33,2.3,501.54,2.56,348.75,3.4,295.42,6m5.84,903.88c-48.75-2.12-75.22-10.22-92.86-17-23.36-9-40-19.88-57.58-37.29s-28.38-34.11-37.5-57.42c-6.85-17.64-15.1-44.08-17.38-92.83-2.48-52.69-3-68.51-3.29-202s.22-149.29,2.53-202c2.08-48.71,10.23-75.21,17-92.84,9-23.39,19.84-40,37.29-57.57s34.1-28.39,57.43-37.51c17.62-6.88,44.06-15.06,92.79-17.38,52.73-2.5,68.53-3,202-3.29s149.31.21,202.06,2.53c48.71,2.12,75.22,10.19,92.83,17,23.37,9,40,19.81,57.57,37.29s28.4,34.07,37.52,57.45c6.89,17.57,15.07,44,17.37,92.76,2.51,52.73,3.08,68.54,3.32,202s-.23,149.31-2.54,202c-2.13,48.75-10.21,75.23-17,92.89-9,23.35-19.85,40-37.31,57.56s-34.09,28.38-57.43,37.5c-17.6,6.87-44.07,15.07-92.76,17.39-52.73,2.48-68.53,3-202.05,3.29s-149.27-.25-202-2.53m407.6-674.61a60,60,0,1,0,59.88-60.1,60,60,0,0,0-59.88,60.1M245.77,503c.28,141.8,115.44,256.49,257.21,256.22S759.52,643.8,759.25,502,643.79,245.48,502,245.76,245.5,361.22,245.77,503m90.06-.18a166.67,166.67,0,1,1,167,166.34,166.65,166.65,0,0,1-167-166.34" transform="translate(-2.5 -2.5)"/></svg><span>Follow @vlskin.la</span></a>
      </div>
    </div>
  </section>

  <section class="sec bone menu" id="facials" aria-labelledby="menu-h">
    <div class="wrap">
      <div class="top">
        <div><div class="eyebrow">Services</div><h2 class="h2" id="menu-h">Facials <em>&amp; pricing.</em></h2></div>
        <a class="link" href="{BOOK}">See all services</a>
      </div>
      {svcs}
      <div class="foot"><a class="btn btn-solid" href="{BOOK}">Book an appointment {ARR}</a><small>Booking opens Vanessa's live calendar.</small></div>
    </div>
  </section>

  <section class="closing" aria-labelledby="close-h">
    {img("vlskin-final", "", "100vw")}
    <div class="wrap on-photo rise">
      <div class="eyebrow">Sherman Oaks · By appointment</div>
      <h2 id="close-h">Your skin, given <em>full attention.</em></h2>
      <p>One client at a time, on Ventura Boulevard in Sherman Oaks.</p>
      <a class="btn btn-light" href="{BOOK}">Book an appointment {ARR}</a>
    </div>
  </section>
</main>
""" + footer()

FORM = """<div class="contact-form rise d1"><h2 class="h2" style="font-size:clamp(36px,3.6vw,52px);margin-bottom:14px">Send her a <em>message.</em></h2><p class="body" style="margin-bottom:34px">Questions about your skin or a facial? Vanessa reads every message and will get back to you herself.</p>
<form name="contact" method="POST" action="/thank-you/" data-netlify="true" netlify-honeypot="bot-field">
  <input type="hidden" name="form-name" value="contact">
  <p hidden><label>Leave this empty: <input name="bot-field"></label></p>
  <div class="f-row">
    <label class="field"><span>First name <i>(required)</i></span><input type="text" name="fname" required autocomplete="given-name"></label>
    <label class="field"><span>Last name <i>(required)</i></span><input type="text" name="lname" required autocomplete="family-name"></label>
  </div>
  <label class="field"><span>Email <i>(required)</i></span><input type="email" name="email" required autocomplete="email"></label>
  <label class="field"><span>Message <i>(required)</i></span><textarea name="message" required></textarea></label>
  <button type="submit" class="btn btn-solid">Send message ARR</button>
  <p class="note">Ready to book? <a href="BOOK">Choose a time online</a> — it's the fastest way in.</p>
</form></div>""".replace("ARR", ARR).replace("BOOK", BOOK)

def contact():
    d = "Contact VL Skin in Sherman Oaks. Questions about facials or your skin? Send Vanessa a message, call (323) 791-2141 or book online."
    return head("Contact | VL Skin by Vanessa", d, "/contact") + "<body>\n" + header("contact", inner=True) + f"""
<main id="main">
  <div class="wrap page-head">
    <div class="eyebrow">Contact</div>
    <h1 class="rise">Reach Vanessa <em>directly.</em></h1>
    <p class="body" style="margin-top:28px;font-size:19px">Texts, emails and messages go straight to her.</p>
    <div style="display:flex;gap:16px;flex-wrap:wrap;margin-top:30px"><a class="btn btn-solid" href="{BOOK}">Book an appointment {ARR}</a><a class="btn btn-line" href="sms:+13237912141">Text Vanessa</a></div>
  </div>
  <div class="wrap contact-grid">
    <div class="contact-info rise">
      <dl>
        <dt><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-7-5.1-7-11a7 7 0 1 1 14 0c0 5.9-7 11-7 11z"/><circle cx="12" cy="10" r="2.6"/></svg><span class="sr">The studio</span></dt><dd><a href="{MAPS}" rel="noopener">{e(ADDR1)}<br>{e(ADDR2)}</a><small>By appointment only</small></dd>
        <dt><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 2 .7 2.9a2 2 0 0 1-.5 2.1L8 10a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.9.6 2.9.7a2 2 0 0 1 1.7 2z"/></svg><span class="sr">Text or call</span></dt><dd><a href="{PHONE_HREF}">{PHONE}</a></dd>
        <dt><svg viewBox="0 0 24 24" aria-hidden="true"><rect x="2" y="4" width="20" height="16" rx="2"/><path d="M22 6l-10 7L2 6"/></svg><span class="sr">Email</span></dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd>
        <dt><svg class="ig" viewBox="0 0 1000 1000" aria-hidden="true"><path d="M295.42,6c-53.2,2.51-89.53,11-121.29,23.48-32.87,12.81-60.73,30-88.45,57.82S40.89,143,28.17,175.92c-12.31,31.83-20.65,68.19-23,121.42S2.3,367.68,2.56,503.46,3.42,656.26,6,709.6c2.54,53.19,11,89.51,23.48,121.28,12.83,32.87,30,60.72,57.83,88.45S143,964.09,176,976.83c31.8,12.29,68.17,20.67,121.39,23s70.35,2.87,206.09,2.61,152.83-.86,206.16-3.39S799.1,988,830.88,975.58c32.87-12.86,60.74-30,88.45-57.84S964.1,862,976.81,829.06c12.32-31.8,20.69-68.17,23-121.35,2.33-53.37,2.88-70.41,2.62-206.17s-.87-152.78-3.4-206.1-11-89.53-23.47-121.32c-12.85-32.87-30-60.7-57.82-88.45S862,40.87,829.07,28.19c-31.82-12.31-68.17-20.7-121.39-23S637.33,2.3,501.54,2.56,348.75,3.4,295.42,6m5.84,903.88c-48.75-2.12-75.22-10.22-92.86-17-23.36-9-40-19.88-57.58-37.29s-28.38-34.11-37.5-57.42c-6.85-17.64-15.1-44.08-17.38-92.83-2.48-52.69-3-68.51-3.29-202s.22-149.29,2.53-202c2.08-48.71,10.23-75.21,17-92.84,9-23.39,19.84-40,37.29-57.57s34.1-28.39,57.43-37.51c17.62-6.88,44.06-15.06,92.79-17.38,52.73-2.5,68.53-3,202-3.29s149.31.21,202.06,2.53c48.71,2.12,75.22,10.19,92.83,17,23.37,9,40,19.81,57.57,37.29s28.4,34.07,37.52,57.45c6.89,17.57,15.07,44,17.37,92.76,2.51,52.73,3.08,68.54,3.32,202s-.23,149.31-2.54,202c-2.13,48.75-10.21,75.23-17,92.89-9,23.35-19.85,40-37.31,57.56s-34.09,28.38-57.43,37.5c-17.6,6.87-44.07,15.07-92.76,17.39-52.73,2.48-68.53,3-202.05,3.29s-149.27-.25-202-2.53m407.6-674.61a60,60,0,1,0,59.88-60.1,60,60,0,0,0-59.88,60.1M245.77,503c.28,141.8,115.44,256.49,257.21,256.22S759.52,643.8,759.25,502,643.79,245.48,502,245.76,245.5,361.22,245.77,503m90.06-.18a166.67,166.67,0,1,1,167,166.34,166.65,166.65,0,0,1-167-166.34" transform="translate(-2.5 -2.5)"/></svg><span class="sr">Instagram</span></dt><dd><a href="{IG}" rel="noopener">@vlskin.la</a></dd>
      </dl>
    </div>
    {FORM}
  </div>
</main>
""" + footer()


INTAKE_FORM = """<form name="intake" id="intakeForm" method="POST" action="https://docs.google.com/forms/d/e/1FAIpQLSeRUDSl35DiqK25osMxyzIvgsKFsu_pwQS7PGMiSh6rro-AAg/formResponse" target="gf_target" class="contact-form rise" style="grid-column:1/-1;max-width:720px">
  <h2 class="h2" style="font-size:clamp(28px,3vw,40px);margin:48px 0 20px">About you</h2>
  <div class="f-row">
    <label class="field"><span>First name <i>(required)</i></span><input type="text" name="entry.735523182" required autocomplete="given-name"></label>
    <label class="field"><span>Last name <i>(required)</i></span><input type="text" name="entry.1314875028" required autocomplete="family-name"></label>
  </div>
  <div class="f-row">
    <label class="field"><span>Email <i>(required)</i></span><input type="email" name="entry.793529864" required autocomplete="email"></label>
    <label class="field"><span>Phone <i>(required)</i></span><input type="tel" name="entry.1515149665" required autocomplete="tel"></label>
  </div>
  <h2 class="h2" style="font-size:clamp(28px,3vw,40px);margin:48px 0 20px">Your skin</h2>
  <div class="field"><span>How would you describe your skin?</span>
    <div class="vl-checks">
      <label><input type="checkbox" data-skin value="Dry"><em>Dry</em></label>
      <label><input type="checkbox" data-skin value="Oily"><em>Oily</em></label>
      <label><input type="checkbox" data-skin value="Combination"><em>Combination</em></label>
      <label><input type="checkbox" data-skin value="Sensitive"><em>Sensitive</em></label>
      <label><input type="checkbox" data-skin value="Acne-prone"><em>Acne-prone</em></label>
      <label><input type="checkbox" data-skin value="Not sure"><em>Not sure</em></label>
    </div>
    <input type="hidden" name="entry.1329602420" id="skinJoin">
  </div>
  <label class="field"><span>Tell me about your skin concerns and what you would like to improve <i>(required)</i></span><textarea name="entry.113322392" required placeholder="Breakouts, texture, dullness, dark spots&#8230;"></textarea></label>
  <label class="field"><span>Any recent skin treatments? <i>(required &#8212; facials, peels, microneedling, laser, waxing, Botox, fillers&#8230; include the treatment and date, or write "none")</i></span><textarea name="entry.1712888855" required></textarea></label>
  <div class="field"><span>Have you used a retinoid (Retin-A, Differin, Renova or similar) in the last 7 days? <i>(required)</i></span>
    <div class="vl-checks">
      <label><input type="radio" name="entry.288020991" value="Yes" required><em>Yes</em></label>
      <label><input type="radio" name="entry.288020991" value="No"><em>No</em></label>
      <label><input type="radio" name="entry.288020991" value="Not sure"><em>Not sure</em></label>
    </div>
  </div>
  <label class="field"><span>Allergies <i>(required &#8212; food, skincare ingredients, seasonal, medications; write "none" if none)</i></span><input type="text" name="entry.1708976141" required></label>
  <label class="field"><span>Your current skincare routine <i>(required &#8212; the products you use morning and evening)</i></span><textarea name="entry.424251057" required placeholder="AM: &#8230;&#10;PM: &#8230;"></textarea></label>
  <div class="field"><span>Are you taking Accutane, or have you taken it in the past 6 months? <i>(required)</i></span>
    <div class="vl-checks">
      <label><input type="radio" name="entry.1038043193" value="Yes" required><em>Yes</em></label>
      <label><input type="radio" name="entry.1038043193" value="No"><em>No</em></label>
    </div>
  </div>
  <label class="field"><span>Medications, supplements or prescriptions you currently take</span><input type="text" name="entry.1118829594"></label>
  <h2 class="h2" style="font-size:clamp(28px,3vw,40px);margin:48px 0 20px">Health</h2>
  <div class="field"><span>Are you currently pregnant, trying to conceive, or breastfeeding? <i>(required)</i></span>
    <div class="vl-checks">
      <label><input type="radio" name="entry.1047232345" value="Yes" required><em>Yes</em></label>
      <label><input type="radio" name="entry.1047232345" value="No"><em>No</em></label>
      <label><input type="radio" name="entry.1047232345" value="Prefer not to say"><em>Prefer not to say</em></label>
    </div>
  </div>
  <label class="field"><span>Do you have a heart condition, pacemaker, metal implant or any implanted medical device? <i>(required &#8212; if yes, please describe; otherwise write "no")</i></span><input type="text" name="entry.1020242460" required></label>
  <label class="field"><span>Any medical conditions I should know about before your appointment? <i>(required &#8212; write "none" if none)</i></span><textarea name="entry.139010765" required></textarea></label>
  <label class="field"><span>Do you spend significant time in the sun or use tanning beds?</span><input type="text" name="entry.398252128"></label>
  <h2 class="h2" style="font-size:clamp(28px,3vw,40px);margin:48px 0 20px">Photos</h2>
  <div class="field"><span>Would you be comfortable with me using photos or videos from your treatment on the VL Skin website and social media?</span>
    <div class="vl-checks">
      <label><input type="radio" name="entry.558237189" value="Yes"><em>Yes</em></label>
      <label><input type="radio" name="entry.558237189" value="Results photos only, no face"><em>Results photos only, no face</em></label>
      <label><input type="radio" name="entry.558237189" value="No"><em>No</em></label>
    </div>
  </div>
  <h2 class="h2" style="font-size:clamp(28px,3vw,40px);margin:48px 0 20px">Consent</h2>
  <div class="waiver"><p><strong>Facial Treatment Consent Form</strong></p>
    <p>I understand that skincare treatments are customized to my individual skin needs and that temporary redness, sensitivity, dryness, peeling, or irritation may occur following treatment.</p>
    <p>I certify that the information I have provided regarding my health history, medications, allergies, skincare products, and recent cosmetic procedures is accurate and complete.</p>
    <p>I understand that treatment results vary from person to person and that no specific results can be guaranteed.</p>
    <p>I agree to inform my esthetician of any changes that may affect my treatment prior to receiving services.</p>
    <p>I agree to follow all recommended aftercare instructions provided following treatment.</p>
    <p>I understand that VL Skin relies on the accuracy of the information I provide and cannot be held responsible for reactions resulting from undisclosed medical conditions, allergies, medications, skincare products, recent treatments, or failure to follow recommended aftercare instructions.</p>
    <p>I have had the opportunity to ask questions regarding my treatment and voluntarily consent to receive skincare services provided by Vanessa Lehnerd, at VL Skin.</p>
    <p>I understand that this consent will remain valid for future treatments unless there are changes to my health history, medications, allergies, skincare routine, or other factors that may affect my treatment.</p>
    <p>I agree to VL Skin&#8217;s cancellation policy: the $25 deposit is non-refundable, but transfers to a future appointment when I reschedule or cancel at least 24 hours in advance.</p></div>
  <label class="vl-agree"><input type="checkbox" name="entry.542934159" value="I agree to the Facial Treatment Consent Form and cancellation policy" required><em>By checking here, I agree to the terms of the Facial Treatment Consent Form <span class="vl-nf-req">(required)</span></em></label>
  <div class="f-row">
    <label class="field"><span>Type your full name as signature <i>(required)</i></span><input type="text" name="entry.2007812664" required></label>
  </div>
  <button type="submit" class="btn btn-solid">Submit intake {ARR}</button>
  <p class="note">Your answers go only to Vanessa.</p>
</form>
<iframe name="gf_target" id="gfFrame" style="display:none" title=""></iframe>
<script>(()=>{const f=document.getElementById('intakeForm');let sent=false;
f.addEventListener('submit',()=>{document.getElementById('skinJoin').value=[...f.querySelectorAll('input[data-skin]:checked')].map(c=>c.value).join(', ');sent=true;setTimeout(()=>{if(sent)location.href='/intake-complete/'},2500)});
document.getElementById('gfFrame').addEventListener('load',()=>{if(sent)location.href='/intake-complete/'});})()</script>"""
INTAKE_FORM = INTAKE_FORM.replace("{ARR}", ARR)

def intake():
    d = "New client intake for VL Skin. A few questions about your skin before your first facial."
    return head("Client intake | VL Skin by Vanessa", d, "/intake", '<meta name="robots" content="noindex">') + "<body>\n" + header("", inner=True) + f"""
<main id="main">
  <div class="wrap page-head" style="padding-bottom:0">
    <div class="eyebrow">New clients</div>
    <h1 class="rise">Before your <em>first visit.</em></h1>
    <p class="body" style="margin-top:28px;font-size:19px">Two minutes, so Vanessa can prepare for your skin before you arrive.</p>
  </div>
  <div class="wrap contact-grid" style="padding-top:0">
    {INTAKE_FORM}
  </div>
</main>
""" + footer()

def intake_complete():
    return head("All set | VL Skin", "Thanks — your intake is in.", "/intake-complete/", '<meta name="robots" content="noindex">') + "<body>\n" + header("", inner=True) + f"""
<main id="main">
  <div class="wrap page-head" style="padding-bottom:clamp(120px,16vw,200px)!important">
    <div class="eyebrow">Intake received</div>
    <h1>You’re all set. <em>See you soon.</em></h1>
    <p class="body" style="margin-top:34px">Vanessa has your answers and will have everything ready for your visit.</p>
    <div style="display:flex;gap:18px;flex-wrap:wrap;margin-top:28px"><a class="btn btn-solid" href="/">Back to the site {ARR}</a></div>
  </div>
</main>
""" + footer()

def thanks():
    return head("Thank you | VL Skin", "Thanks for your message.", "/thank-you/", '<meta name="robots" content="noindex">') + "<body>\n" + header("", inner=True) + f"""
<main id="main">
  <div class="wrap page-head" style="padding-bottom:clamp(120px,16vw,200px)!important">
    <div class="eyebrow">Message sent</div>
    <h1>Thank you. <em>Vanessa will be in touch soon.</em></h1>
    <p class="body" style="margin-top:34px">In the meantime, you can book online any time.</p>
    <div style="display:flex;gap:18px;flex-wrap:wrap;margin-top:28px"><a class="btn btn-solid" href="{BOOK}">Book an appointment {ARR}</a><a class="btn btn-line" href="/">Back home</a></div>
  </div>
</main>
""" + footer()

JS = r"""(()=>{
const d=document,h=d.getElementById('hdr'),mb=d.getElementById('mbook'),inner=h.classList.contains('inner');
const onS=()=>{const y=scrollY;if(!inner)h.classList.toggle('solid',y>40);if(mb&&!inner)mb.classList.toggle('show',y>innerHeight*.8)};
addEventListener('scroll',onS,{passive:true});onS();
const b=d.getElementById('burger'),dr=d.getElementById('drawer');
const setM=o=>{d.body.classList.toggle('menu-open',o);b.setAttribute('aria-expanded',o);b.setAttribute('aria-label',o?'Close menu':'Open menu');dr.setAttribute('aria-hidden',!o);d.body.style.overflow=o?'hidden':''};
b.addEventListener('click',()=>setM(!d.body.classList.contains('menu-open')));
dr.querySelectorAll('a').forEach(a=>a.addEventListener('click',()=>setM(false)));
addEventListener('keydown',e=>{if(e.key==='Escape')setM(false)});
const io=new IntersectionObserver(es=>es.forEach(e=>{if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}}),{rootMargin:'0px 0px -8% 0px',threshold:.08});
d.querySelectorAll('.rise').forEach(el=>io.observe(el));
const t=d.getElementById('rvTrack');
if(t){const s=[...t.children],bars=[...d.getElementById('rvBar').children],c=d.getElementById('rvCount');let i=0,timer;
 const go=n=>{s[i].classList.remove('on');s[i].setAttribute('aria-hidden','true');bars[i].classList.remove('on');i=(n+s.length)%s.length;s[i].classList.add('on');s[i].setAttribute('aria-hidden','false');bars[i].classList.add('on');c.textContent=String(i+1).padStart(2,'0')+' / '+String(s.length).padStart(2,'0')};
 const auto=()=>{clearInterval(timer);if(!matchMedia('(prefers-reduced-motion: reduce)').matches)timer=setInterval(()=>go(i+1),8000)};
 d.getElementById('rvPrev').onclick=()=>{go(i-1);auto()};d.getElementById('rvNext').onclick=()=>{go(i+1);auto()};
 bars.forEach((x,k)=>x.onclick=()=>{go(k);auto()});
 let sx=null;t.addEventListener('touchstart',e=>sx=e.touches[0].clientX,{passive:true});
 t.addEventListener('touchend',e=>{if(sx==null)return;const dx=e.changedTouches[0].clientX-sx;if(Math.abs(dx)>40){go(i+(dx<0?1:-1));auto()}sx=null});
 auto();}
const y=d.getElementById('yr');if(y)y.textContent=new Date().getFullYear();
const pf=new Set();const pre=a=>{if(!a||a.origin!==location.origin||pf.has(a.pathname)||a.pathname===location.pathname)return;pf.add(a.pathname);const l=d.createElement('link');l.rel='prefetch';l.href=a.pathname;d.head.appendChild(l)};
d.addEventListener('mouseover',e=>pre(e.target.closest&&e.target.closest('a[href^="/"]')),{passive:true});
d.addEventListener('touchstart',e=>pre(e.target.closest&&e.target.closest('a[href^="/"]')),{passive:true});
})();
"""

REDIRECTS = """/book  s=:s  https://book.squareup.com/appointments/bj9b3g5pm6ix2a/location/LF4TMKNX3GC0X/services/:s  302!
/book/  s=:s  https://book.squareup.com/appointments/bj9b3g5pm6ix2a/location/LF4TMKNX3GC0X/services/:s  302!
/book  https://book.squareup.com/appointments/bj9b3g5pm6ix2a/location/LF4TMKNX3GC0X/services  302!
/book/*  https://book.squareup.com/appointments/bj9b3g5pm6ix2a/location/LF4TMKNX3GC0X/services  302!
/book-preview*  https://book.squareup.com/appointments/bj9b3g5pm6ix2a/location/LF4TMKNX3GC0X/services  302!
/home  /  301
/home-*  /  301
/contact-1  /contact  301
/services-store*  /#facials  301
/facials  /#facials  301
/new-page-1  /  301
/cart  /  301
"""


def book():
    style = '<style>main{padding-top:84px}.bookbar{height:64px;display:flex;align-items:center;background:var(--cream)}.bookbar .wrap{display:flex;align-items:baseline;justify-content:space-between;gap:16px}.bookbar h1{font-size:clamp(22px,3vw,30px);margin:0}.depnote{font-size:13px;letter-spacing:.06em;opacity:.75;white-space:nowrap}.bookfill{overflow:hidden;height:1700px;background:#fff;border-top:36px solid #fff;box-shadow:0 -37px 0 -36px var(--line)}.bookfill iframe{display:block;width:100%;height:calc(100% + 64px);margin-top:-64px;border:0}@media (max-width:900px){html,body{height:100%;overflow:hidden;overscroll-behavior:none}main{padding-top:72px}.bookbar{height:76px}.bookbar .wrap{display:block;padding-top:12px}.bookbar h1{font-size:21px;white-space:nowrap}.depnote{display:block;margin-top:5px;font-size:11px;letter-spacing:.02em}.bookfill{height:calc(100vh - 172px);height:calc(100dvh - 172px);border-top-width:24px}}</style>'
    return head("Book your facial | VL Skin", "Book your facial with Vanessa \u2014 choose a service and pick your time.", "/book/", extra=style) + "<body>\n" + header("book", inner=True) + f"""
<main id="main">
  <div class="bookbar"><div class="wrap"><h1>Book your facial<em>.</em></h1><span class="depnote">$25 deposit · transfers with 24-hr notice · <a href="/intake/" style="color:inherit">Intake form</a></span></div></div>
  <div class="bookfill">
    <iframe id="bookframe" title="Book an appointment with Vanessa" src="https://book.squareup.com/appointments/bj9b3g5pm6ix2a/location/LF4TMKNX3GC0X/services"></iframe>
  </div>
</main>
<script>(()=>{{const s=new URLSearchParams(location.search).get('s');if(s&&/^[A-Z0-9]{{10,40}}$/.test(s)){{document.getElementById('bookframe').src='https://book.squareup.com/appointments/bj9b3g5pm6ix2a/location/LF4TMKNX3GC0X/services/'+s;const n=document.querySelector('.depnote');if(n)n.innerHTML='Tap <b>Add</b>, then <b>Next</b> to pick your time &middot; $25 deposit';}}}})()</script>
</body></html>"""

def book_preview():
    return '<!doctype html><html><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url=/book/"><title>Book | VL Skin</title></head><body><a href="/book/">Book a facial</a></body></html>'

def booking_test():
    style = """<style>
html,body{height:100%}
body{display:flex;flex-direction:column;overflow:hidden;background:var(--cream)}
main{flex:1;display:flex;flex-direction:column;min-height:0;padding-top:84px}
.bk-head{padding:clamp(22px,3vw,40px) 0 clamp(18px,2.2vw,28px)}
.bk-head .wrap{display:flex;align-items:flex-end;justify-content:space-between;gap:24px;flex-wrap:wrap}
.bk-head h1{font-size:clamp(30px,3.4vw,46px);line-height:1.05;margin:10px 0 0}
.bk-notes{display:flex;gap:22px;flex-wrap:wrap;font-size:13px;color:var(--muted);letter-spacing:.02em}
.bk-notes span{display:flex;align-items:center;gap:8px}
.bk-notes span::before{content:"";width:5px;height:5px;border-radius:50%;background:var(--brass)}
.bk-notes a{color:var(--ink);text-decoration:underline;text-underline-offset:3px}
.bk-frame{flex:1;min-height:0;padding-bottom:clamp(16px,2.5vw,36px)}
.bk-frame .wrap{height:100%}
.bk-card{height:100%;background:#fff;border:1px solid var(--line);border-radius:6px;overflow:hidden;box-shadow:0 24px 60px -36px rgba(43,31,29,.35)}
.bk-card iframe{display:block;width:100%;height:calc(100% + 64px);margin-top:-64px;border:0}
@media (max-width:900px){
 main{padding-top:72px}
 .bk-head{padding:18px 0 14px}
 .bk-head h1{font-size:28px;margin-top:6px}
 .bk-head .eyebrow{display:none}
 .bk-notes{gap:6px 16px;font-size:12px}
 .bk-frame{padding-bottom:0}
 .bk-frame .wrap{padding:0}
 .bk-card{border-radius:0;border-left:0;border-right:0;box-shadow:none}
}
#mbook,footer{display:none!important}
</style>"""
    return head("Book your facial | VL Skin", "Book your facial with Vanessa.", "/booking-test/", extra='<meta name="robots" content="noindex">' + style) + "<body>\n" + header("book", inner=True) + f"""
<main id="main">
  <div class="bk-head"><div class="wrap">
    <div><div class="eyebrow">Online booking</div><h1>Book your facial.</h1></div>
    <div class="bk-notes"><span>$25 deposit holds your time</span><span>New clients: <a href="/intake/">intake form</a></span><span>Questions? <a href="sms:+13237912141">Text Vanessa</a></span></div>
  </div></div>
  <div class="bk-frame"><div class="wrap"><div class="bk-card">
    <iframe id="bookframe" title="Book an appointment with Vanessa" src="{SQ}"></iframe>
  </div></div></div>
</main>
<script>(()=>{{const s=new URLSearchParams(location.search).get('s');if(s&&/^[A-Z0-9]{{10,40}}$/.test(s))document.getElementById('bookframe').src='{SQ}/'+s}})()</script>
</body></html>"""

HEADERS = """/fonts/*
  Cache-Control: public, max-age=31536000, immutable
/assets/*
  Cache-Control: public, max-age=31536000, immutable
/images/*
  Cache-Control: public, max-age=604800, stale-while-revalidate=2592000
"""

def main():
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "publish")
    w = lambda p, s: (os.makedirs(os.path.dirname(os.path.join(out, p)), exist_ok=True), open(os.path.join(out, p), "w").write(s))
    w("index.html", home()); w("contact/index.html", contact()); w("thank-you/index.html", thanks()); w("intake/index.html", intake()); w("intake-complete/index.html", intake_complete()); w("booking-test/index.html", booking_test()); 
    w("assets/vl.js", JS); w("_redirects", REDIRECTS); w("_headers", HEADERS)
    w("robots.txt", "User-agent: *\nAllow: /\nSitemap: https://vlskin.la/sitemap.xml\n")
    w("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
      '<url><loc>https://vlskin.la/</loc></url><url><loc>https://vlskin.la/contact</loc></url></urlset>\n')
    w("404.html", head("Page not found | VL Skin", DESC, "/404") + "<body>\n" + header("", inner=True) +
      f'<main id="main"><div class="wrap page-head" style="padding-bottom:160px"><div class="eyebrow">404</div><h1>This page has <em>moved.</em></h1>'
      f'<div style="display:flex;gap:18px;flex-wrap:wrap;margin-top:36px"><a class="btn btn-solid" href="/">Go home {ARR}</a><a class="btn btn-line" href="{BOOK}">Book a facial</a></div></div></main>' + footer())
    print("built")

if __name__ == "__main__":
    main()
