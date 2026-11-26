#!/usr/bin/env python3
"""Builds the Golden Sunset Reiki static site into ./site"""
import json, os, pathlib

SITE = "https://goldensunsetreiki.com"
IG = "https://www.instagram.com/healing_reiki_/"
IG_HANDLE = "@healing_reiki_"
SPA = "https://alissaonlinestore.square.site/"
NAME = "Golden Sunset Reiki"
PHONE = "(575) 740-3470"
TEL = "+15757403470"
ADDR = "1000 Locust St"
CITY = "Truth or Consequences"
STATE = "NM"
ZIP = "87901"
PRICE = "55"
OUT = pathlib.Path(__file__).parent / "site"

NAV = [("/", "Home"), ("/about/", "About Darlene"), ("/sessions/", "Sessions"),
       ("/faq/", "FAQ"), ("/book/", "Book")]

CSS = """
:root{--ink:#2b1a2e;--ink2:#5a4458;--plum:#3d2240;--rose:#c9787a;--amber:#e8964a;--gold:#f2b84b;
--cream:#fdf6ec;--sand:#f6e7d2;--line:#ead6bd;--max:68rem}
*{box-sizing:border-box}
html{-webkit-text-size-adjust:100%}
body{margin:0;font:1.0625rem/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,Helvetica,Arial,sans-serif;color:var(--ink);background:var(--cream)}
h1,h2,h3,.brand{font-family:"Iowan Old Style","Palatino Linotype",Palatino,Georgia,serif;font-weight:600;line-height:1.2;color:var(--plum)}
h1{font-size:clamp(2.1rem,5vw,3.3rem);margin:0 0 .6rem}
h2{font-size:clamp(1.5rem,3vw,2rem);margin:0 0 .8rem}
h3{font-size:1.2rem;margin:0 0 .4rem}
p{margin:0 0 1rem}
a{color:#9a3f2c}
a[href^="tel:"]{white-space:nowrap}
a:hover{color:var(--plum)}
.wrap{max-width:var(--max);margin:0 auto;padding:0 1.25rem}
.skip{position:absolute;left:-999px}.skip:focus{left:1rem;top:1rem;background:#fff;padding:.5rem 1rem;z-index:10}
header.site{background:var(--plum);color:#fff}
header.site .wrap{display:flex;align-items:center;justify-content:space-between;gap:1rem;padding-top:.8rem;padding-bottom:.8rem;flex-wrap:wrap}
.brand{display:flex;align-items:center;gap:.6rem;color:#fff;text-decoration:none;font-size:1.3rem}
.brand svg{width:40px;height:40px;flex:none}
nav ul{display:flex;flex-wrap:wrap;gap:.2rem 1.1rem;list-style:none;margin:0;padding:0}
nav a{color:#fbe3c4;text-decoration:none;font-size:.98rem;padding:.3rem 0;display:inline-block}
nav a:hover,nav a[aria-current=page]{color:#fff;box-shadow:inset 0 -2px var(--gold)}
.hero{background:linear-gradient(180deg,#3d2240 0%,#7a3b54 38%,#c9787a 66%,#e8964a 86%,#f2b84b 100%);color:#fff;position:relative;overflow:hidden}
.hero .wrap{padding-top:3.5rem;padding-bottom:9rem;position:relative;z-index:1}
.hero h1{color:#fff;max-width:20ch}
.hero p.lead{font-size:1.2rem;max-width:36rem;color:#fff6ea}
.hero svg.land{position:absolute;left:0;right:0;bottom:-1px;width:100%;height:auto;display:block}
.page-hero{background:linear-gradient(180deg,#3d2240,#8a4458 70%,#c9787a);color:#fff}
.page-hero .wrap{padding-top:2.6rem;padding-bottom:2.6rem}
.page-hero h1{color:#fff}.page-hero p{color:#fff3e4;max-width:40rem;font-size:1.12rem;margin:0}
.btn{display:inline-block;background:var(--gold);color:var(--plum);font-weight:700;text-decoration:none;padding:.8rem 1.4rem;border-radius:999px;border:2px solid var(--gold)}
.btn:hover{background:#fff;color:var(--plum);border-color:#fff}
.btn.ghost{background:transparent;color:#fff;border-color:#fff}
.btn.ghost:hover{background:#fff;color:var(--plum)}
.btn.dark{background:var(--plum);color:#fff;border-color:var(--plum)}
.btn.dark:hover{background:#5a3260;border-color:#5a3260;color:#fff}
.btns{display:flex;flex-wrap:wrap;gap:.8rem;margin-top:1.4rem}
section{padding:3.2rem 0}
section.alt{background:var(--sand)}
.grid{display:grid;gap:1.25rem;grid-template-columns:repeat(auto-fit,minmax(15rem,1fr))}
.facts{grid-template-columns:repeat(auto-fit,minmax(17rem,1fr))}
.card{background:#fff;border:1px solid var(--line);border-radius:14px;padding:1.4rem}
.price{display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:1rem;background:#fff;border:1px solid var(--line);border-left:6px solid var(--amber);border-radius:14px;padding:1.5rem 1.6rem}
.price .amt{font-family:Georgia,serif;font-size:2.6rem;color:var(--plum);line-height:1}
.price .amt small{font-size:1rem;color:var(--ink2)}
.two{display:grid;gap:2rem;grid-template-columns:1fr}
@media(min-width:52rem){.two{grid-template-columns:1.2fr 1fr;align-items:start}}
ul.check{list-style:none;padding:0;margin:0 0 1rem}
ul.check li{padding-left:1.6rem;position:relative;margin:.35rem 0}
ul.check li:before{content:"";position:absolute;left:0;top:.55rem;width:.7rem;height:.7rem;border-radius:50%;background:var(--amber)}
ol.steps{padding-left:1.3rem}ol.steps li{margin:.5rem 0}
details{background:#fff;border:1px solid var(--line);border-radius:12px;padding:1rem 1.2rem;margin:0 0 .75rem}
summary{cursor:pointer;font-weight:700;color:var(--plum)}
details p{margin:.7rem 0 0}
.note{font-size:.95rem;color:var(--ink2);border-top:1px solid var(--line);padding-top:1rem;margin-top:1.5rem}
.placeholder{background:#fff3c4;outline:2px dashed #d89b00;padding:0 .2rem}
.cta{background:var(--plum);color:#fff;text-align:center}
.cta h2{color:#fff}.cta p{color:#fbe3c4;max-width:36rem;margin:0 auto 1rem}
.cta .btns{justify-content:center}
.iglink{display:inline-flex;align-items:center;gap:.45rem;white-space:nowrap}
.ig{width:1.15em;height:1.15em;flex:none}
.photo{width:100%;height:auto;border-radius:16px;box-shadow:0 18px 40px -18px #3d2240;display:block}
.thumb{width:120px;height:150px;object-fit:cover;border-radius:12px;float:right;margin:0 0 .6rem 1rem}
.portrait{aspect-ratio:4/5;border-radius:16px;background:linear-gradient(180deg,#7a3b54,#e8964a);display:flex;align-items:flex-end;justify-content:center;color:#fff;font-size:.9rem;padding:1rem;text-align:center}
footer{background:#2b1a2e;color:#e9d6c8;font-size:.95rem}
footer .wrap{padding-top:2.4rem;padding-bottom:2rem;display:grid;gap:1.5rem;grid-template-columns:repeat(auto-fit,minmax(13rem,1fr))}
footer a{color:#fbd38a}
footer h2{font-size:1.05rem;color:#fff;margin-bottom:.5rem}
footer p{margin:0 0 .4rem}
.legal{border-top:1px solid #4a3450;padding:1rem 1.25rem;text-align:center;font-size:.85rem;color:#c8b3c3}
.legal a{color:#e9c58a}
"""

IGICON = '<svg class="ig" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17.3" cy="6.7" r="1.2" fill="currentColor"/></svg>'

LOGO = """<svg viewBox="0 0 64 64" aria-hidden="true"><defs><linearGradient id="lg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f2b84b"/><stop offset="1" stop-color="#e8964a"/></linearGradient></defs><circle cx="32" cy="32" r="31" fill="#2b1a2e"/><path d="M14 38a18 18 0 0 1 36 0z" fill="url(#lg)"/><g stroke="#f2b84b" stroke-width="2.4" stroke-linecap="round"><path d="M32 13v5M18 18l3 3.5M46 18l-3 3.5M10 29h4.5M54 29h-4.5"/></g><path d="M6 44h52" stroke="#c9787a" stroke-width="3" stroke-linecap="round"/><path d="M14 50h36" stroke="#c9787a" stroke-width="2.4" stroke-linecap="round" opacity=".7"/></svg>"""

LAND = """<svg class="land" viewBox="0 0 1440 220" preserveAspectRatio="none" aria-hidden="true"><circle cx="1040" cy="120" r="78" fill="#fde3a0" opacity=".85"/><path d="M0 150 L120 120 L230 138 L330 96 L420 110 L520 70 L600 92 L700 84 L780 118 L880 104 L980 140 L1100 112 L1220 128 L1330 100 L1440 118 V220 H0Z" fill="#7a3b54" opacity=".55"/><path d="M0 178 L160 160 L300 172 L420 150 L560 166 L700 140 L760 150 L800 132 L860 150 L1000 162 L1160 150 L1300 170 L1440 156 V220 H0Z" fill="#3d2240" opacity=".85"/><path d="M0 200 C240 186 480 210 720 198 C960 186 1200 210 1440 196 V220 H0Z" fill="#fdf6ec"/></svg>"""


def schema():
    return {
        "@context": "https://schema.org",
        "@type": "HealthAndBeautyBusiness",
        "@id": SITE + "/#business",
        "name": NAME,
        "url": SITE + "/",
        "sameAs": [IG],
        "telephone": PHONE,
        "description": "Reiki sessions with Reiki Master Darlene Hanson at Alissa & Company Spa in Truth or Consequences, New Mexico.",
        "address": {"@type": "PostalAddress", "streetAddress": ADDR, "addressLocality": CITY,
                    "addressRegion": STATE, "postalCode": ZIP, "addressCountry": "US"},
        "location": {"@type": "DaySpa", "name": "Alissa & Company Spa", "url": SPA},
        "areaServed": ["Truth or Consequences, NM", "Elephant Butte, NM", "Williamsburg, NM", "Sierra County, NM"],
        "image": SITE + "/img/darlene.jpg",
        "founder": {"@type": "Person", "name": "Darlene Hanson", "jobTitle": "Reiki Master", "image": SITE + "/img/darlene.jpg"},
        "makesOffer": {"@type": "Offer", "price": PRICE, "priceCurrency": "USD",
                       "itemOffered": {"@type": "Service", "name": "30-minute Reiki session"}},
    }


def page(path, title, desc, body, extra_ld=None):
    navs = "".join(
        f'<li><a href="{h}"{" aria-current=page" if h == path else ""}>{t}</a></li>' for h, t in NAV)
    ld = [schema()] + ([extra_ld] if extra_ld else [])
    ldjs = "".join(f'<script type="application/ld+json">{json.dumps(x)}</script>' for x in ld)
    canon = SITE + path
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/img/darlene.jpg">
<meta name="theme-color" content="#3d2240">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<style>{CSS}</style>
{ldjs}
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="site"><div class="wrap">
<a class="brand" href="/">{LOGO}<span>{NAME}</span></a>
<nav aria-label="Main"><ul>{navs}</ul></nav>
</div></header>
<main id="main">
{body}
</main>
<footer>
<div class="wrap">
<div><h2>{NAME}</h2><p>Reiki with Darlene Hanson, Reiki Master</p><p>At <a href="{SPA}" rel="noopener">Alissa &amp; Company Spa</a></p><p><a class="iglink" href="{IG}" rel="noopener">{IGICON}<span>Instagram {IG_HANDLE}</span></a></p></div>
<div><h2>Visit</h2><p>{ADDR}<br>{CITY}, {STATE} {ZIP}</p><p><a href="https://www.google.com/maps/search/?api=1&query=1000+Locust+St+Truth+or+Consequences+NM+87901">Get directions</a></p><p><a href="/visiting/">Visiting from out of town</a></p></div>
<div><h2>Book</h2><p>Call the spa: <a href="tel:{TEL}">{PHONE}</a></p><p>30-minute session · ${PRICE}</p></div>
</div>
<div class="legal">Reiki is a relaxation practice. It does not diagnose or treat any medical condition and is not a substitute for medical care. · &copy; 2026 {NAME} · Website by <a href="https://loticdigital.tech/">Lotic Digital</a></div>
</footer>
</body>
</html>
"""


BOOK_BTNS = f'<a class="btn" href="tel:{TEL}">Call to book {PHONE}</a>'

HOME = f"""
<section class="hero"><div class="wrap">
<h1>Reiki in Truth or Consequences</h1>
<p class="lead">Slow down, breathe, and rest. Gentle 30-minute Reiki sessions with Reiki Master Darlene Hanson at Alissa &amp; Company Spa.</p>
<div class="btns">{BOOK_BTNS}<a class="btn ghost" href="/sessions/">What to expect</a></div>
</div>{LAND}</section>

<section><div class="wrap two">
<div>
<h2>A quiet half hour, just for you</h2>
<p>Reiki is a gentle, hands-on (or hands-just-above) practice. You stay fully clothed and rest on a comfortable table while Darlene places her hands lightly at a series of positions from head to feet.</p>
<p>Most people simply feel calm. Some feel warmth, tingling or deep relaxation, and some drift off. There is nothing you need to do or believe. Just show up and rest.</p>
<p><a href="/sessions/">See how a session works &rarr;</a></p>
</div>
<div class="price" aria-label="Price">
<div><h3>Reiki session</h3><p style="margin:0">30 minutes · fully clothed</p></div>
<div class="amt">${PRICE}</div>
</div>
</div></section>

<section class="alt"><div class="wrap">
<h2>Why people come in</h2>
<div class="grid">
<div class="card"><h3>To unwind</h3><p>A quiet break from a busy week, a long drive or a stressful season.</p></div>
<div class="card"><h3>To rest deeply</h3><p>Many people say they feel calmer and more settled afterward.</p></div>
<div class="card"><h3>Alongside a soak</h3><p>Pair a session with T or C's hot springs for a full day of rest.</p></div>
<div class="card"><h3>As a gift to yourself</h3><p>Thirty minutes where nobody needs anything from you.</p></div>
</div>
</div></section>

<section><div class="wrap two">
<div>
<h2>Meet Darlene</h2>
<p>Darlene Hanson is a Reiki Master who has been practicing Reiki for about eight years. She began her training with Brenda Valencia, then completed Level II and Master training. She is a professionally insured practitioner and sees clients as an independent practitioner at Alissa &amp; Company Spa.</p>
<p><a href="/about/">Read Darlene's story &rarr;</a></p>
</div>
<div class="card"><picture><source srcset="/img/darlene-sm.webp" type="image/webp"><img class="thumb" src="/img/darlene-sm.jpg" width="320" height="400" alt="Darlene Hanson" loading="lazy"></picture><h3>Where to find her</h3><p>Alissa &amp; Company Spa<br>{ADDR}, {CITY}, {STATE} {ZIP}</p><p>Book through the spa: <a href="tel:{TEL}">{PHONE}</a></p></div>
</div></section>

<section class="alt"><div class="wrap">
<h2>Gifts and rewards</h2>
<div class="grid">
<div class="card"><h3>Gift certificates</h3><p>Give someone a quiet half hour. Certificates are sold through Alissa &amp; Company Spa and can be used for Reiki with Darlene or any other service at the spa.</p></div>
<div class="card"><h3>Punch card</h3><p>Every session earns a punch. After your 10th visit, your next session is free.</p></div>
<div class="card"><h3>Referral rewards</h3><p>Send a friend Darlene's way and earn a 5% referral reward.</p></div>
</div>
<p style="margin-top:1.2rem">Ask about gift certificates, punch cards and referrals when you call the spa at <a href="tel:{TEL}">{PHONE}</a>.</p>
</div></section>
<section class="cta"><div class="wrap">
<h2>Ready to rest?</h2>
<p>Call Alissa &amp; Company Spa to book a 30-minute Reiki session with Darlene.</p>
<div class="btns">{BOOK_BTNS}</div>
</div></section>
"""

ABOUT = f"""
<section class="page-hero"><div class="wrap"><h1>About Darlene Hanson</h1><p>Reiki Master · Truth or Consequences, New Mexico</p></div></section>
<section><div class="wrap two">
<div>
<h2>Eight years of Reiki</h2>
<p>Darlene Hanson has been practicing Reiki for about eight years. She first learned Reiki in person from her teacher, Brenda Valencia, and went on to complete her Level II and Reiki Master training through an established online Reiki program.</p>
<h2>How Reiki found her</h2>
<p>Darlene didn't go looking for Reiki. It found her. She came across it online while researching other healing modalities, and the more she learned, the clearer it became: this was her calling. Inspired by the practice, she has been sharing it with clients ever since.</p>
<h2>Training and credentials</h2>
<ul class="check">
<li>Reiki Master</li>
<li>First trained with Brenda Valencia</li>
<li>Level II and Master training completed</li>
<li>Insured through Beauty &amp; Bodywork Insurance</li>
<li>Independent practitioner at <a href="{SPA}" rel="noopener">Alissa &amp; Company Spa</a></li>
</ul>
<p><a class="iglink" href="{IG}" rel="noopener">{IGICON}<span>Follow Darlene on Instagram {IG_HANDLE}</span></a></p>
</div>
<div><picture><source srcset="/img/darlene.webp" type="image/webp"><img class="photo" src="/img/darlene.jpg" width="640" height="800" alt="Darlene Hanson, Reiki Master, smiling"></picture></div>
</div></section>
<section class="cta"><div class="wrap"><h2>Book a session with Darlene</h2><p>30 minutes · ${PRICE} · booked through the spa</p><div class="btns">{BOOK_BTNS}</div></div></section>
"""

SESSIONS = f"""
<section class="page-hero"><div class="wrap"><h1>Reiki sessions</h1><p>One simple option: a 30-minute session for ${PRICE}.</p></div></section>
<section><div class="wrap">
<div class="price"><div><h2 style="margin:0 0 .3rem">30-minute Reiki session</h2><p style="margin:0">With Darlene Hanson, Reiki Master · at Alissa &amp; Company Spa</p></div><div class="amt">${PRICE}</div></div>
<div class="btns">{BOOK_BTNS.replace('class="btn"', 'class="btn dark"')}</div>
</div></section>
<section class="alt"><div class="wrap two">
<div>
<h2>What happens in a session</h2>
<ol class="steps">
<li><strong>Fill out a short form.</strong> Before every session, you'll fill out a brief intake form. Arriving a few minutes early gives you time to complete it without rushing.</li>
<li><strong>Settle in.</strong> Darlene will ask how you're feeling and whether there's anything she should know, like areas you'd rather she not touch.</li>
<li><strong>Lie down, fully clothed.</strong> You rest on a padded table. Shoes come off; everything else stays on.</li>
<li><strong>Gentle hand positions.</strong> Darlene places her hands lightly on, or just above, a series of positions from your head to your feet. There is no massage or pressure.</li>
<li><strong>Rest.</strong> Close your eyes and breathe. You don't need to do anything. Falling asleep is completely fine.</li>
<li><strong>Take your time getting up.</strong> Have some water, and give yourself a few quiet minutes before driving.</li>
</ol>
</div>
<div class="card">
<h3>Good to know</h3>
<ul class="check">
<li>Arrive a few minutes early for the intake form</li>
<li>Wear comfortable clothes</li>
<li>Light touch only, or hands-off if you prefer</li>
<li>Tell Darlene if anything feels uncomfortable</li>
<li>Drink water afterward</li>
<li>Plan a calm hour after, if you can</li>
</ul>
</div>
</div></section>
<section><div class="wrap">
<h2>Gifts and rewards</h2>
<div class="grid">
<div class="card"><h3>Gift certificates</h3><p>Give someone a quiet half hour. Certificates are sold through Alissa &amp; Company Spa and can be used for Reiki with Darlene or any other service at the spa.</p></div>
<div class="card"><h3>Punch card</h3><p>Every session earns a punch. After your 10th visit, your next session is free.</p></div>
<div class="card"><h3>Referral rewards</h3><p>Send a friend Darlene's way and earn a 5% referral reward.</p></div>
</div>
<p style="margin-top:1.2rem">Ask about gift certificates, punch cards and referrals when you call the spa at <a href="tel:{TEL}">{PHONE}</a>.</p>
</div></section>
<section><div class="wrap">
<p class="note">Reiki is offered for relaxation and general well-being. It does not diagnose, treat or cure any medical condition and is not a substitute for care from a doctor or licensed professional. Keep taking any medication and following any treatment your provider has given you.</p>
</div></section>
"""

FAQS = [
    ("What is Reiki?", "Reiki is a gentle Japanese relaxation practice. The practitioner rests their hands lightly on or just above the body in a series of positions. Most people experience it as a deeply restful half hour."),
    ("Do I need to undress?", "No. You stay fully clothed the whole time. You'll just take off your shoes."),
    ("Does it hurt?", "No. There's no massage, pressure or manipulation, only light touch. If you'd rather not be touched, Darlene can work with her hands just above your body."),
    ("What will I feel?", "It varies. Many people feel calm and relaxed. Some notice warmth, tingling or heaviness, and some fall asleep. Feeling nothing in particular is normal too."),
    ("Do I have to believe in it?", "No. You don't need any particular beliefs, religious or otherwise. Just come as you are."),
    ("Is there any paperwork?", "Yes. Before every session, you'll fill out a short intake form. Plan to arrive a few minutes early so you have time to complete it."),
    ("Do I need more than one session?", "No. A single session is a complete experience on its own. That said, Darlene recommends follow-up sessions to get the most out of Reiki, and many clients find the benefits build when they come back regularly."),
    ("How long is a session and what does it cost?", f"Sessions are 30 minutes and cost ${PRICE}."),
    ("How do I book?", f"Sessions are booked through Alissa &amp; Company Spa. Call <a href=\"tel:{TEL}\">{PHONE}</a>."),
    ("What days are sessions available?", "Monday through Sunday. Times vary, so call the spa to check availability."),
    ("Do you offer gift certificates?", f"Yes. Gift certificates are available through Alissa &amp; Company Spa. They can be used for a Reiki session with Darlene or for any other service at the spa. Call <a href=\"tel:{TEL}\">{PHONE}</a> to buy one."),
    ("Do you have a loyalty or referral program?", "Yes. With the punch card, your next session is free after your 10th visit. Darlene also offers a 5% referral reward when you send a friend her way. Ask the spa for details when you book."),
    ("Where are you located?", f"Darlene sees clients at Alissa &amp; Company Spa, {ADDR}, {CITY}, {STATE} {ZIP}."),
    ("Is Reiki a replacement for medical care?", "No. Reiki is a relaxation practice. It does not diagnose or treat illness and should never replace care from your doctor or other licensed professionals. Many people enjoy it alongside their regular care."),
    ("Is Darlene trained and insured?", "Yes. Darlene is a Reiki Master with about eight years of practice. She trained first with Brenda Valencia, completed Level II and Master training, and is insured through Beauty &amp; Bodywork Insurance."),
]


def faq_page():
    items = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQS)
    import re
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a).replace("&amp;", "&")}} for q, a in FAQS]}
    body = f"""
<section class="page-hero"><div class="wrap"><h1>Reiki questions</h1><p>Common questions from first-time clients.</p></div></section>
<section><div class="wrap" style="max-width:48rem">{items}</div></section>
<section class="cta"><div class="wrap"><h2>Still have a question?</h2><p>Call the spa and they'll help you out.</p><div class="btns">{BOOK_BTNS}</div></div></section>
"""
    return body, ld


BOOK = f"""
<section class="page-hero"><div class="wrap"><h1>Book a Reiki session</h1><p>Sessions are booked through Alissa &amp; Company Spa.</p></div></section>
<section><div class="wrap two">
<div>
<h2>Call to book</h2>
<p>Call Alissa &amp; Company Spa and ask for a Reiki session with Darlene.</p>
<p style="font-size:1.6rem;margin:.5rem 0 1rem"><a href="tel:{TEL}"><strong>{PHONE}</strong></a></p>
<div class="price"><div><h3>30-minute Reiki session</h3><p style="margin:0">With Darlene Hanson, Reiki Master</p></div><div class="amt">${PRICE}</div></div>
<h3 style="margin-top:1.4rem">Gift certificates</h3><p>Available through the spa and good for Reiki with Darlene or any other spa service. Just ask when you call.</p>
<h3 style="margin-top:1.4rem">Rewards</h3><p>Ask for a punch card: after your 10th visit, your next session is free. Referring a friend earns a 5% referral reward.</p>
<h3 style="margin-top:1.4rem">When</h3><p>Sessions are available Monday through Sunday. Times and availability vary, so call the spa to find an opening that works for you.</p>
</div>
<div class="card">
<h3>Location</h3>
<p><a href="{SPA}" rel="noopener">Alissa &amp; Company Spa</a><br>{ADDR}<br>{CITY}, {STATE} {ZIP}</p>
<p><a class="btn dark" href="https://www.google.com/maps/search/?api=1&query=1000+Locust+St+Truth+or+Consequences+NM+87901">Get directions</a></p>
<p style="font-size:.95rem;color:var(--ink2)">Serving Truth or Consequences, Elephant Butte, Williamsburg and Sierra County. Driving in? See our <a href="/visiting/">visitor guides</a>.</p>
</div>
</div></section>
"""

NOTFOUND = f"""
<section class="page-hero"><div class="wrap"><h1>Page not found</h1><p>That page drifted off with the sunset.</p></div></section>
<section><div class="wrap"><p><a class="btn dark" href="/">Back to home</a></p></div></section>
"""


from cities import CITIES

DAY = """<div class="grid">
<div class="card"><h3>Soak in the hot springs</h3><p>T or C sits on natural geothermal hot springs, and the historic bathhouse district is a short walk from the spa. A soak before or after Reiki makes a perfect pair.</p></div>
<div class="card"><h3>Visit Elephant Butte Lake</h3><p>Elephant Butte Lake State Park, just north of town, is home to New Mexico's largest lake. Walk the shore or catch the sunset over the water.</p></div>
<div class="card"><h3>Stay for the stars</h3><p>Sierra County has dark, clear skies. Stay the night and finish the day under a sky full of stars.</p></div>
</div>"""


def city_page(c):
    facts = "".join(f'<div class="card"><h3>{t}</h3><p>{d}</p></div>' for t, d in c["facts"])
    others = " · ".join(f'<a href="/visiting/{o["slug"]}/">{o["name"]}</a>' for o in CITIES if o is not c)
    return f"""
<section class="page-hero"><div class="wrap"><h1>Reiki for {c["name"]} visitors</h1><p>{c["intro"]}</p></div></section>
<section><div class="wrap two">
<div>
<h2>Getting to T or C from {c["name"]}</h2>
<p><strong>{c["miles"][0].upper()+c["miles"][1:]}, {c["time"]}.</strong> {c["route"]}</p>
<p>Sessions are in person at Alissa &amp; Company Spa, {ADDR}, {CITY}. Call ahead to book, since times vary from day to day.</p>
</div>
<div class="price"><div><h3>30-minute Reiki session</h3><p style="margin:0">With Darlene Hanson, Reiki Master</p></div><div class="amt">${PRICE}</div></div>
</div></section>
<section class="alt"><div class="wrap">
<h2>A few things we love about {c["name"]}</h2>
<div class="grid facts">{facts}</div>
</div></section>
<section><div class="wrap">
<h2>Make a day of it in T or C</h2>
{DAY}
</div></section>
<section class="cta"><div class="wrap"><h2>Plan your visit from {c["name"]}</h2><p>Call the spa to book your session before you head out.</p><div class="btns">{BOOK_BTNS}</div></div></section>
<section><div class="wrap"><p class="note">Also visiting from: {others} · <a href="/visiting/">All visitor guides</a></p></div></section>
"""


def visiting_hub():
    cards = "".join(f'<div class="card"><h3><a href="/visiting/{c["slug"]}/">{c["name"]}</a></h3><p>{c["miles"][0].upper()+c["miles"][1:]} · {c["time"]}</p></div>' for c in CITIES)
    return f"""
<section class="page-hero"><div class="wrap"><h1>Coming from out of town?</h1><p>Plenty of Darlene's clients drive in for a Reiki session and a hot springs soak. Here's how to get here from around New Mexico.</p></div></section>
<section><div class="wrap"><div class="grid">{cards}</div></div></section>
<section class="alt"><div class="wrap two">
<div>
<h2>About Truth or Consequences</h2>
<p>The town was called Hot Springs until 1950, when residents voted to rename it after the radio quiz show <em>Truth or Consequences</em>. Host Ralph Edwards had promised to broadcast from the first town that took the name.</p>
<p>Today T or C is known for its natural hot springs, its historic bathhouse district and its slow, friendly pace. It's a good place to rest.</p>
</div>
<div class="card"><h3>Where sessions happen</h3><p>Alissa &amp; Company Spa<br>{ADDR}, {CITY}, {STATE} {ZIP}</p><p>Book: <a href="tel:{TEL}">{PHONE}</a></p></div>
</div></section>
<section><div class="wrap"><h2>Make a day of it</h2>{DAY}</div></section>
"""


def main():
    import shutil
    shutil.copytree(pathlib.Path(__file__).parent/"assets", OUT/"img", dirs_exist_ok=True)
    pages = {
        "index.html": ("/", "Reiki in Truth or Consequences, NM | Golden Sunset Reiki",
                       f"Gentle 30-minute Reiki sessions with Reiki Master Darlene Hanson at Alissa & Company Spa in Truth or Consequences, NM. ${PRICE}. Call to book.", HOME, None),
        "about/index.html": ("/about/", "About Darlene Hanson, Reiki Master | Golden Sunset Reiki",
                             "Darlene Hanson is a Reiki Master with about eight years of practice, trained with Brenda Valencia and insured, at Alissa & Company Spa in T or C.", ABOUT, None),
        "sessions/index.html": ("/sessions/", "Reiki Sessions & Price | Golden Sunset Reiki, T or C",
                                f"What to expect in a 30-minute Reiki session in Truth or Consequences, NM. Fully clothed, light touch, ${PRICE}.", SESSIONS, None),
        "book/index.html": ("/book/", "Book Reiki in Truth or Consequences | Golden Sunset Reiki",
                            f"Book a 30-minute Reiki session with Darlene Hanson through Alissa & Company Spa, 1000 Locust St, Truth or Consequences. Call {PHONE}.", BOOK, None),
    }
    pages["visiting/index.html"] = ("/visiting/", "Visiting T or C for Reiki | Golden Sunset Reiki",
        "Driving to Truth or Consequences for Reiki? Distances and drive times from Las Cruces, Alamogordo, Silver City, Albuquerque and Santa Fe.", visiting_hub(), None)
    for c in CITIES:
        pages[f"visiting/{c['slug']}/index.html"] = (f"/visiting/{c['slug']}/", f"Reiki Near {c['name']}, NM | Golden Sunset Reiki in T or C",
            f"Visiting from {c['name']}? T or C is {c['miles']} away. Book a 30-minute Reiki session with Darlene Hanson and make a hot springs day of it.", city_page(c), None)
    fb, fld = faq_page()
    pages["faq/index.html"] = ("/faq/", "Reiki FAQ | Golden Sunset Reiki, Truth or Consequences",
                               "Answers to common Reiki questions: what it is, what you'll feel, what to wear, price and how to book in T or C.", fb, fld)
    for f, (p, t, d, b, ld) in pages.items():
        fp = OUT / f
        fp.parent.mkdir(parents=True, exist_ok=True)
        fp.write_text(page(p, t, d, b, ld))
    (OUT / "404.html").write_text(page("/404", "Page not found | Golden Sunset Reiki", "Page not found.", NOTFOUND))
    (OUT / "favicon.svg").write_text(LOGO.replace(' aria-hidden="true"', ' xmlns="http://www.w3.org/2000/svg"'))
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    urls = "".join(f"<url><loc>{SITE}{p}</loc></url>" for p, *_ in pages.values())
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    (OUT / "llms.txt").write_text(f"""# {NAME}

> Reiki sessions with Reiki Master Darlene Hanson at Alissa & Company Spa, {ADDR}, {CITY}, {STATE} {ZIP}.

- Service: 30-minute Reiki session, ${PRICE}. Fully clothed, light touch.
- Practitioner: Darlene Hanson, Reiki Master, about eight years of practice, first trained with Brenda Valencia, insured through Beauty & Bodywork Insurance. Independent practitioner at Alissa & Company Spa.
- Booking: through Alissa & Company Spa, {PHONE}.
- Instagram: {IG_HANDLE} ({IG})
- Gift certificates (usable for any spa service), a punch card (free session after the 10th visit) and a 5% referral reward.
- Reiki is a relaxation practice and is not a substitute for medical care.

## Pages
- [Home]({SITE}/)
- [About Darlene]({SITE}/about/)
- [Sessions]({SITE}/sessions/)
- [FAQ]({SITE}/faq/)
- [Book]({SITE}/book/)
- [Visiting from out of town]({SITE}/visiting/)
""" + "".join(f"- [Visiting from {c['name']}]({SITE}/visiting/{c['slug']}/)\n" for c in CITIES))
    print("built", sorted(str(p.relative_to(OUT)) for p in OUT.rglob("*") if p.is_file()))


if __name__ == "__main__":
    main()
