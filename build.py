#!/usr/bin/env python3
"""Builds the VL Skin static site into ./publish"""
import json, html, os

SQ = "https://book.squareup.com/appointments/bj9b3g5pm6ix2a/location/LF4TMKNX3GC0X/services"
BOOK = "/book/"
IG = "https://www.instagram.com/vlskin.la/"
ADDR1, ADDR2 = "13542 Ventura Blvd (Studio 5)", "Sherman Oaks, CA 91423"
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
        "address": {"@type": "PostalAddress", "streetAddress": "13542 Ventura Blvd, Studio 5",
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
<link rel="stylesheet" href="/assets/vl.css?v=11">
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
    <nav aria-label="Main">{nav('/', 'Home', 'home')}{nav(BOOK, 'Book your facial', 'book')}{nav('/about/', 'About', 'about')}</nav>
    <a class="logo" href="/" aria-label="VL Skin home"><img class="ll" src="/images/logo-light.png" alt="VL Skin" width="640" height="203"><img class="ld" src="/images/logo-dark.png" alt="" width="640" height="203"></a>
    <div class="hdr-cta"><a class="btn" href="{BOOK}" aria-label="Book a facial"><span class="hide-sm">Book a facial</span><span class="show-sm">Book</span></a></div>
  </div>
</header>
<div class="drawer" id="drawer" aria-hidden="true">
  <a class="big" href="/">Home</a>
  <a class="big" href="{BOOK}">Book your facial</a>
  <a class="big" href="/about/">About</a>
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
        <ul><li><a href="/">Home</a></li><li><a href="/#facials">Facials &amp; pricing</a></li><li><a href="/about/">About</a></li><li><a href="{BOOK}">Book online</a></li></ul>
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
        link = f'<a class="svc-link" href="/book/?s={sid}" aria-label="Book {e(n)}"></a>' if sid else ""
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
        <div class="price-card"><span class="num">$99</span><span class="what"><b>First-time client special</b>1 hr 5 min</span></div>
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
      <div class="pic frame rise">{img("vlskin-hero", "Vanessa giving a steam facial in her Sherman Oaks studio", "100vw")}</div>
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

def about():
    d = "Meet Vanessa, the California licensed esthetician behind VL Skin in Sherman Oaks. Text, call, email or send her a message."
    style = """<style>
.ab-hero{padding:calc(84px + clamp(40px,6vw,88px)) 0 clamp(72px,9vw,128px)}
.ab-hero .split{align-items:start}
.ab-hero .pic{grid-column:1/span 6;aspect-ratio:4/5;position:sticky;top:110px}
.ab-hero .pic img{width:100%;height:100%;object-fit:cover;object-position:50% 30%}
.ab-hero .txt{grid-column:8/span 5;padding-top:clamp(8px,2vw,32px)}
.ab-hero h1{font-size:clamp(52px,6.4vw,96px);line-height:.95;margin:0 0 clamp(36px,4vw,56px)}
.ab-hero .open{font:300 clamp(24px,2.3vw,32px)/1.3 var(--serif);color:var(--ink);margin:0 0 32px;padding-left:22px;border-left:1px solid var(--brass)}
.ab-hero .body p{font-size:17px;line-height:1.75;margin:0 0 20px;max-width:34em}
.ab-hero .creds{margin-top:40px}
.ab-hero .cta{display:flex;gap:16px;flex-wrap:wrap;margin-top:40px}
.ab-quote{padding:clamp(72px,9vw,128px) 0;text-align:center}
.ab-quote blockquote{margin:0 auto;max-width:880px;font:300 clamp(26px,3vw,42px)/1.32 var(--serif)}
.ab-quote figcaption{margin-top:30px;font:450 11px/1 var(--sans);letter-spacing:.24em;text-transform:uppercase;color:rgba(248,242,236,.7)}
.ab-contact{background:var(--bone);padding-top:clamp(80px,10vw,140px)}
.ab-contact .head{display:grid;grid-template-columns:repeat(12,1fr);gap:0 clamp(20px,3vw,40px);align-items:end;margin-bottom:clamp(48px,6vw,80px)}
.ab-contact .head>div:first-child{grid-column:1/-1}
.ab-contact .head h2{grid-column:1/span 7;font-size:clamp(44px,5.6vw,84px);line-height:.98;margin:0}
.ab-contact .head .side{grid-column:9/span 4}
.ab-contact .head .side p{margin:0 0 22px;font-size:17px;color:var(--muted)}
@media(max-width:900px){
 .ab-hero .pic{grid-column:1/-1;position:static;aspect-ratio:4/5;margin-bottom:40px}
 .ab-hero .txt{grid-column:1/-1;padding-top:0}
 .ab-hero h1{order:-1}
 .ab-contact .head h2,.ab-contact .head .side{grid-column:1/-1}
 .ab-contact .head .side{margin-top:24px}
}
</style>"""
    return head("About Vanessa | VL Skin in Sherman Oaks", d, "/about/", style) + "<body>\n" + header("about", inner=True) + f"""
<main id="main">
  <section class="ab-hero" aria-labelledby="ab-h">
    <div class="wrap split">
      <div class="pic frame rise">{img("vlskin-dsc03300", "Portrait of Vanessa, the esthetician behind VL Skin, in her Sherman Oaks studio", "(max-width: 900px) 100vw, 46vw", eager=True)}</div>
      <div class="txt rise d1">
        <div class="eyebrow">About</div>
        <h1 id="ab-h">Meet <em>Vanessa.</em></h1>
        <p class="open">No face is like yours, and yours is always changing.</p>
        <div class="body">
        <p>Skin keeps a quiet record of your life: the weather, the week you’ve had, how you’ve slept, what you’ve asked of it. It is always changing, and it is always telling you something.</p>
        <p>Vanessa’s work is to read that story. Each facial begins with questions and a close look, then takes shape around what your skin is saying that day. She explains what she sees and why she reaches for each product.</p>
        <p>You leave knowing your skin a little better than when you arrived, and how to care for it until you return.</p></div>
        <div class="creds"><div><b>California</b>Licensed esthetician</div><div><b>Paul Mitchell</b>Skin honors graduate</div></div>
        <div class="cta"><a class="btn btn-solid" href="{BOOK}">Book an appointment {ARR}</a><a class="btn btn-line" href="#contact">Ask a question</a></div>
      </div>
    </div>
  </section>
  <section class="dark ab-quote" aria-label="A client review">
    <figure class="wrap rise" style="margin:0 auto">
      <blockquote>“I’ve been searching for years to find an esthetician in the valley who cares for skin on a custom level.”</blockquote>
      <figcaption>Rachel B. · Google review</figcaption>
    </figure>
  </section>
  <section class="ab-contact" id="contact" aria-label="Contact Vanessa">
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
  </section>
</main>
""" + footer()


INTAKE_FORM = """<form name="intake" id="intakeForm" novalidate method="POST" action="https://docs.google.com/forms/d/e/1FAIpQLSeRUDSl35DiqK25osMxyzIvgsKFsu_pwQS7PGMiSh6rro-AAg/formResponse" target="gf_target" class="contact-form rise" style="grid-column:1/-1;max-width:720px">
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
  <p class="vl-sum" id="intakeSum" role="alert" hidden></p>
  <button type="submit" class="btn btn-solid">Submit intake {ARR}</button>
  <p class="note">Your answers go only to Vanessa.</p>
</form>
<iframe name="gf_target" id="gfFrame" style="display:none" title=""></iframe>
<style>
#intakeForm .miss>span,#intakeForm .miss em{color:#9b2c2c}
#intakeForm .miss input:not([type=radio]):not([type=checkbox]),#intakeForm .miss textarea{border-bottom-color:#9b2c2c;box-shadow:0 1px 0 #9b2c2c}
#intakeForm .miss .vl-checks label{border-color:#9b2c2c}
#intakeForm .vl-err{display:block;margin-top:8px;font:500 13px/1.4 var(--sans);color:#9b2c2c}
#intakeForm .vl-agree.miss input{outline:2px solid #9b2c2c;outline-offset:2px}
.vl-sum{margin:0 0 18px;padding:14px 16px;border-radius:6px;background:#f6e3e1;color:#7a2222;font:500 15px/1.5 var(--sans)}
</style>
<script>(()=>{const f=document.getElementById('intakeForm');let sent=false;const fmtTel=i=>{if(!i)return;i.setAttribute('maxlength','16');i.setAttribute('placeholder','(555) 555-5555');i.addEventListener('input',()=>{let d=i.value.replace(/\D/g,'');if(d.length>10&&d[0]==='1')d=d.slice(1);d=d.slice(0,10);i.value=d.length<4?d:d.length<7?'('+d.slice(0,3)+') '+d.slice(3):'('+d.slice(0,3)+') '+d.slice(3,6)+'-'+d.slice(6)})};fmtTel(f.querySelector('input[type=tel]'));
const box=el=>el.closest('.field,.vl-agree')||el.parentElement;
const msg=el=>el.type==='radio'?'Please choose one.':el.type==='checkbox'?'Please check this box to continue.':el.type==='email'&&el.value.trim()?'Please enter a valid email, like name@example.com.':'Please fill this in.';
const bad=el=>{if(el.type==='radio')return !f.querySelector('input[name="'+el.name+'"]:checked');if(el.type==='checkbox')return !el.checked;const v=el.value.trim();if(!v)return true;if(el.type==='email')return !/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(v);return false};
const sum=document.getElementById('intakeSum');
const say=n=>n===1?'One question still needs an answer. It is marked in red above.':n+' questions still need an answer. They are marked in red above.';
const unmark=b=>{b.classList.remove('miss');const e=b.classList.contains('vl-agree')?b.nextElementSibling:b.querySelector('.vl-err');e&&e.classList&&e.classList.contains('vl-err')&&e.remove()};
function check(){f.querySelectorAll('.miss').forEach(unmark);const seen=new Set(),miss=[];
 f.querySelectorAll('[required]').forEach(el=>{const k=el.type==='radio'?'r:'+el.name:el;if(seen.has(k))return;seen.add(k);if(!bad(el))return;const b=box(el);b.classList.add('miss');const e=document.createElement('small');e.className='vl-err';e.textContent=msg(el);if(b.classList.contains('vl-agree'))b.after(e);else b.appendChild(e);miss.push(b)});
 sum.hidden=!miss.length;if(miss.length)sum.textContent=say(miss.length);return miss}
const recheck=e=>{const el=e.target;if(!el.matches||!el.matches('input,textarea'))return;const b=box(el);if(!b.classList.contains('miss'))return;const req=b.querySelector('[required]');if(req&&!bad(req)){unmark(b);const n=f.querySelectorAll('.miss').length;sum.hidden=!n;if(n)sum.textContent=say(n)}};
f.addEventListener('input',recheck);f.addEventListener('change',recheck);
f.addEventListener('submit',e=>{const miss=check();if(miss.length){e.preventDefault();miss[0].scrollIntoView({behavior:'smooth',block:'center'});const t=miss[0].querySelector('input,textarea');t&&setTimeout(()=>t.focus({preventScroll:true}),400);return}document.getElementById('skinJoin').value=[...f.querySelectorAll('input[data-skin]:checked')].map(c=>c.value).join(', ');
try{const val=n=>{const el=f.querySelector('[name="'+n+'"]');return el?el.value.trim():''};const answers=[];f.querySelectorAll('.field').forEach(fl=>{const q=fl.querySelector(':scope>span');if(!q)return;const qt=q.childNodes[0]?q.childNodes[0].textContent.trim():q.textContent.trim();let a='';const r=fl.querySelector('input[type=radio]:checked');const sk=[...fl.querySelectorAll('input[data-skin]:checked')].map(c=>c.value);const t=fl.querySelector('input[type=text],input[type=email],input[type=tel],textarea');if(r)a=r.value;else if(sk.length)a=sk.join(', ');else if(t)a=t.value.trim();if(a)answers.push([qt,a])});
const ag=f.querySelector('input[name="entry.542934159"]');if(ag&&ag.checked)answers.push(['Consent','Agreed to the Facial Treatment Consent Form']);
fetch('/.netlify/functions/intake',{method:'POST',keepalive:true,headers:{'content-type':'application/json'},body:JSON.stringify({email:val('entry.793529864'),phone:val('entry.1515149665'),given_name:val('entry.735523182'),family_name:val('entry.1314875028'),answers})}).catch(()=>{})}catch(_){}sent=true;setTimeout(()=>{if(sent)location.href='/intake-complete/'},2500)});
document.getElementById('gfFrame').addEventListener('load',()=>{if(sent)location.href='/intake-complete/'});})()</script>"""
INTAKE_FORM = INTAKE_FORM.replace("{ARR}", ARR)

def intake():
    d = "New client intake for VL Skin. A few questions about your skin before your first facial."
    return head("Client intake | VL Skin by Vanessa", d, "/intake/", '<meta name="robots" content="noindex">') + "<body>\n" + header("", inner=True) + f"""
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

REDIRECTS = """/f/:id  https://docs.google.com/document/d/:id/edit  302!
/contact/  /about/#contact  301!
/contact  /about/#contact  301!
/book-new*  /book/  301!
/book-preview*  https://book.squareup.com/appointments/bj9b3g5pm6ix2a/location/LF4TMKNX3GC0X/services  302!
/home  /  301
/home-*  /  301
/contact-1  /about/#contact  301
/services-store*  /#facials  301
/facials  /#facials  301
/new-page-1  /  301
/cart  /  301
"""


def book():
    style = """<style>
.bk{display:grid;grid-template-columns:minmax(0,1fr) 340px;gap:clamp(32px,5vw,72px);align-items:start;padding-top:clamp(130px,12vw,150px);padding-bottom:120px}
.bk-top{grid-column:1/-1;display:flex;align-items:flex-end;justify-content:space-between;gap:24px;flex-wrap:wrap}
.bk-top h1{font-size:clamp(34px,3.6vw,52px);line-height:1.04;margin:12px 0 0}
.steps{display:flex;gap:26px;font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:var(--muted)}
.steps>span{display:flex;align-items:center;gap:9px}
.steps b{display:inline-grid;place-items:center;width:22px;height:22px;border-radius:50%;border:1px solid var(--line);font-weight:500;font-size:10px;letter-spacing:0}
.steps .on{color:var(--ink)}.steps .on b{background:var(--ink);color:var(--cream);border-color:var(--ink)}
.grp{font-size:11px;letter-spacing:.22em;text-transform:uppercase;color:var(--muted);margin:38px 0 6px;display:flex;align-items:center;gap:14px}
.grp:first-child{margin-top:0}
.grp::after{content:"";flex:1;height:1px;background:var(--line)}
.svc2{display:grid;grid-template-columns:1fr auto;gap:6px 24px;padding:24px 4px;border-bottom:1px solid var(--line);cursor:pointer;transition:background .2s;border-radius:6px}
.svc2:hover{background:rgba(255,255,255,.45)}
.svc2 h2{font-size:22px;margin:0;display:flex;align-items:center;gap:12px;flex-wrap:wrap}
.svc2 .tag{font:500 9px/1 var(--sans);letter-spacing:.18em;text-transform:uppercase;background:var(--ink);color:var(--cream);padding:6px 9px;border-radius:20px;white-space:nowrap}
.svc2 .pr{font-family:var(--serif);font-size:22px;text-align:right}
.svc2 .meta{font-size:11px;letter-spacing:.16em;text-transform:uppercase;color:var(--muted)}
.svc2 p{grid-column:1/-1;margin:6px 0 0;color:var(--muted);font-size:15px;line-height:1.6;max-width:620px}
.svc2 .pick{grid-column:1/-1;justify-self:start;margin-top:10px;font:500 11px/1 var(--sans);letter-spacing:.2em;text-transform:uppercase;color:var(--ink);background:none;border:0;padding:6px 0;cursor:pointer;text-decoration:none}
.svc2.sel{background:#fff;border:1px solid var(--ink);padding:24px 22px;margin:8px 0}
.svc2.sel .pick{color:var(--brass)}
.addons{grid-column:1/-1;margin-top:16px;border-top:1px solid var(--line);padding-top:14px;display:none}
.svc2.sel .addons{display:block}
.addons .lbl{font-size:11px;letter-spacing:.2em;text-transform:uppercase;color:var(--muted);margin-bottom:6px}
.ao{display:flex;gap:14px;padding:10px 0;border-bottom:1px solid var(--line);font-size:15px}
.ao:last-child{border-bottom:0}
.ao span:first-child{flex:1}.ao span:last-child{color:var(--muted);font-size:13px}
.sum{position:sticky;top:110px;background:#fff;border:1px solid var(--line);border-radius:6px;padding:28px;box-shadow:0 24px 60px -40px rgba(43,31,29,.4)}
.sum h2{font-size:24px;margin:0 0 18px}
.sum .row{display:flex;justify-content:space-between;gap:12px;font-size:15px;padding:10px 0;border-bottom:1px solid var(--line)}
.sum .row.sub{font-size:13px;color:var(--muted)}
.sum .dep{font-size:12px;color:var(--muted);margin-top:14px;line-height:1.55}
.sum .btn{width:100%;justify-content:center;margin-top:20px}
.sum .btn.dis{opacity:.35;pointer-events:none}
.sum .note{font-size:12px;color:var(--muted);margin-top:14px;text-align:center}
.sum .note a{color:var(--ink);text-decoration:underline;text-underline-offset:3px}
#mbook{display:none!important}
@media(max-width:900px){
 .bk{grid-template-columns:1fr;padding-top:110px;padding-bottom:40px}
 .steps{gap:12px}.steps>span i{display:none}
 .sum{position:fixed;left:0;right:0;bottom:0;top:auto;border-radius:16px 16px 0 0;padding:16px 20px calc(18px + env(safe-area-inset-bottom));z-index:20;box-shadow:0 -12px 40px -20px rgba(43,31,29,.35)}
 .sum h2,.sum .row.sub,.sum .dep,.sum .note{display:none}
 .sum .row{border:0;padding:0 0 2px;font-size:15px}
 .sum .btn{margin-top:10px}
 footer{padding-bottom:150px}
}
</style>"""
    groups = [("Start here", ["First-Time Client Special"]),
              ("Facials", ["Essential Facial", "Signature Facial", "Nano Infusion Facial", "Firming Peptide Facial"]),
              ("Treatments", ["Microdermabrasion Facial", "Microdermabrasion + Oxygen Infusion Facial", "Customized Peel Facial · No Downtime", "The Back Facial"])]
    ALL5 = ["led", "nano", "hf", "micro", "oxy"]
    info = {
      "First-Time Client Special": ("DW3CXB4X5ZXCHLDQDO6XQCB6", 99, "1 hr 5 min", "A skin analysis and a customized facial, with one treatment chosen for your skin: LED, oxygen infusion, microdermabrasion or high frequency.", ALL5),
      "Essential Facial": ("SS35KFPBONPUJAXSMQ5HYZ7Z", 100, "45 min", "A focused refresh: double cleanse, skin analysis, exfoliation, extractions as needed and finishing skincare.", ALL5),
      "Signature Facial": ("QTALNY6LC4LELE6OKVDTRDWL", 110, "1 hr", "Vanessa’s core facial, built around your skin that day. Extractions as needed, a treatment mask and LED light therapy.", ["nano", "hf", "micro", "oxy"]),
      "Nano Infusion Facial": ("RTQJVXSZYXTHTI62B6NK76A5", 135, "1 hr 15 min", "For skin that looks tired or dull. Nano infusion with a customized vitamin C or peptide ampoule, LED therapy and a treatment mask.", ["hf", "micro", "oxy"]),
      "Firming Peptide Facial": ("YUYAHW3LXVG6YRKEBILPJR37", 145, "1 hr 15 min", "An age-defying treatment: Circadia’s firming peptide mask, advanced peptides and red LED light therapy.", ["nano", "hf", "micro", "oxy"]),
      "Microdermabrasion Facial": ("M5AKVOP5SOLAZM7KXMSHX4WH", 120, "1 hr 10 min", "", ALL5),
      "Microdermabrasion + Oxygen Infusion Facial": ("F6XW4XGBFWYV6EDPXR7QYWQW", 130, "1 hr 15 min", "", ALL5),
      "Customized Peel Facial · No Downtime": ("3GKQ5UV4GV2YREDFDE7FLR5R", 140, "1 hr 10 min", "", ALL5),
      "The Back Facial": ("WO6PLXO47FBMY2SHNZXOKNZP", 100, "45 min", "", ALL5)}
    AO = {"led": ("LED light therapy", "+10 min · $10"), "nano": ("Nano infusion", "+10 min · $25"), "hf": ("High frequency", "+5 min · $10"), "micro": ("Microdermabrasion", "+10 min · $15"), "oxy": ("Oxygen infusion", "+5 min · $10")}
    rows = []
    for g, names in groups:
        rows.append(f'<div class="grp">{g}</div>')
        for n in names:
            sid, p, d, desc, ao = info[n]
            first = n.startswith("First-Time")
            tag = '<span class="tag">New clients</span>' if first else ""
            adds = "".join(f'<div class="ao"><span>{AO[k][0]}</span><span>{AO[k][1]}</span></div>' for k in ao)
            rows.append(f'<article class="svc2" data-id="{sid}" data-n="{e(n)}" data-p="{p}" data-d="{d}"><h2>{e(n)}{tag}</h2><div class="pr">${p}</div><div class="meta">{d}</div>'
                        + (f'<p>{e(desc)}</p>' if desc else "")
                        + f'<a class="pick" href="{SQ}/{sid}">Select {ARR}</a><div class="addons"><div class="lbl">Optional add-ons · you’ll choose these on the next step</div>{adds}</div></article>')
    js = """<script>(()=>{const d=document,L=[...d.querySelectorAll('.svc2')],S=d.getElementById('sum');
const pick=(a,scroll)=>{L.forEach(x=>{x.classList.toggle('sel',x===a);x.querySelector('.pick').innerHTML=x===a?'\\u2713 Selected':'Select <span class="arr" aria-hidden="true">\\u2192</span>'});
 S.querySelector('.row').innerHTML='<span>'+a.dataset.n+'</span><span>$'+a.dataset.p+'</span>';S.querySelector('.row.sub').textContent=a.dataset.d+' \\u00b7 add-ons and time on the next step';
 const b=S.querySelector('.btn');b.href='"""+SQ+"""/'+a.dataset.id;b.classList.remove('dis');b.removeAttribute('aria-disabled');history.replaceState(null,'','?s='+a.dataset.id);if(scroll)a.scrollIntoView({block:'nearest',behavior:'smooth'})};
L.forEach(a=>{a.addEventListener('click',ev=>{if(a.classList.contains('sel')&&ev.target.closest('.pick'))return;ev.preventDefault();pick(a,true)})});
const s=new URLSearchParams(location.search).get('s');const f=L.find(x=>x.dataset.id===s);if(f)pick(f,false);})()</script>"""
    return head("Book your facial | VL Skin", "Choose your facial with Vanessa in Sherman Oaks, then pick a time. First facial $99.", "/book/", extra=style) + "<body>\n" + header("book", inner=True) + f"""
<main id="main">
<div class="wrap bk">
 <div class="bk-top">
  <div><div class="eyebrow">Online booking</div><h1>Choose your facial.</h1></div>
  <div class="steps" aria-label="Booking steps"><span class="on"><b>1</b><i>Facial</i></span><span><b>2</b><i>Time</i></span><span><b>3</b><i>Details</i></span><span><b>4</b><i>Confirm</i></span></div>
 </div>
 <div class="bk-list">{"".join(rows)}</div>
 <aside class="sum" id="sum" aria-live="polite">
  <h2>Your appointment</h2>
  <div class="row"><span>Choose a facial to start</span></div>
  <div class="row sub">Add-ons and time come next</div>
  <div class="dep">A $25 deposit holds your time. The rest is paid at your visit.</div>
  <a class="btn btn-solid dis" aria-disabled="true" href="{SQ}">Choose a time {ARR}</a>
  <div class="note">New client? <a href="/intake/">Intake form</a></div>
 </aside>
</div>
</main>
{js}
""" + footer()

def book_preview():
    return '<!doctype html><html><head><meta charset="utf-8"><meta name="robots" content="noindex"><meta http-equiv="refresh" content="0;url=/book/"><title>Book | VL Skin</title></head><body><a href="/book/">Book a facial</a></body></html>'

def book_new():
    body = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "src", "booking.html"), encoding="utf-8").read()
    return head("Book your facial | VL Skin", "Choose your facial with Vanessa in Sherman Oaks, and pick a time online. First facial $99.", "/book/") + "<body>\n" + header("book", inner=True) + body + footer()

HEADERS = """/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: SAMEORIGIN
  Permissions-Policy: camera=(), microphone=(), geolocation=()
/fonts/*
  Cache-Control: public, max-age=31536000, immutable
/assets/*
  Cache-Control: public, max-age=31536000, immutable
/images/*
  Cache-Control: public, max-age=604800, stale-while-revalidate=2592000
"""

def main():
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "publish")
    w = lambda p, s: (os.makedirs(os.path.dirname(os.path.join(out, p)), exist_ok=True), open(os.path.join(out, p), "w").write(s))
    w("index.html", home()); w("about/index.html", about()); w("thank-you/index.html", thanks()); w("intake/index.html", intake()); w("intake-complete/index.html", intake_complete()); w("book/index.html", book_new()); 
    w("assets/vl.js", JS); w("_redirects", REDIRECTS); w("_headers", HEADERS)
    w("robots.txt", "User-agent: *\nAllow: /\nSitemap: https://vlskin.la/sitemap.xml\n")
    w("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'
      '<url><loc>https://vlskin.la/</loc></url><url><loc>https://vlskin.la/about/</loc></url><url><loc>https://vlskin.la/book/</loc></url></urlset>\n')
    w("404.html", head("Page not found | VL Skin", DESC, "/404", '<meta name="robots" content="noindex">') + "<body>\n" + header("", inner=True) +
      f'<main id="main"><div class="wrap page-head" style="padding-bottom:160px"><div class="eyebrow">404</div><h1>This page has <em>moved.</em></h1>'
      f'<div style="display:flex;gap:18px;flex-wrap:wrap;margin-top:36px"><a class="btn btn-solid" href="/">Go home {ARR}</a><a class="btn btn-line" href="{BOOK}">Book a facial</a></div></div></main>' + footer())
    print("built")

if __name__ == "__main__":
    main()
