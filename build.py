#!/usr/bin/env python3
"""Builds the Golden Sunset Reiki static site into ./site

Design (Dec 30, 2026): modern pass modeled on fieldsofheshbon.com.
Full-bleed sunset hero, see-through header that turns solid on scroll,
phone menu + sticky Call/Directions bar (site.js), numbered cards,
dark bands, +/x FAQ, sections that fade in, installable app icons.
"""
import json, pathlib, re, shutil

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
MAP = "https://www.google.com/maps/search/?api=1&amp;query=1000+Locust+St+Truth+or+Consequences+NM+87901"
VER = "20261231"
ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "site"

NAV = [("/sessions/", "Sessions"), ("/about/", "About Darlene"), ("/faq/", "FAQ"),
       ("/visiting/", "Visiting"), ("/book/", "Book")]

CSS = """
/* VOICE calm, warm, unhurried. IDEA golden hour over the T or C mesas.
   PICTURE layered sunset scene. COLOUR soft lavender, ember, gold. TYPE Sora + Plus Jakarta Sans. */
@font-face{font-family:Sora;src:url(/fonts/sora.woff2) format("woff2");font-weight:100 800;font-display:optional}
@font-face{font-family:"Plus Jakarta Sans";src:url(/fonts/jakarta.woff2) format("woff2");font-weight:200 800;font-display:optional}
:root{--deep:#2c1d4f;--night:#46336f;--plum:#5d4397;--plum2:#7859b5;--rose:#c9787a;--ember:#e8864a;--gold:#f5bd45;--gold-l:#fdf0cf;
--ink:#241a33;--muted:#645a74;--line:#ecdfd3;--bg:#fcf8f2;--card:#fff;--r:20px;--max:1180px}
*{box-sizing:border-box;min-width:0}
html{-webkit-text-size-adjust:100%;scroll-padding-top:84px}
body{margin:0;font:17px/1.65 "Plus Jakarta Sans",system-ui,-apple-system,"Segoe UI",sans-serif;color:var(--ink);background:var(--bg);overflow-x:clip}
h1,h2,h3,.brand,.num,summary{font-family:Sora,"Plus Jakarta Sans",system-ui,sans-serif;letter-spacing:-.02em}
h1{font-size:clamp(2.4rem,6vw,4.1rem);line-height:1.04;margin:0 0 1.1rem;font-weight:800;text-wrap:balance}
h2{font-size:clamp(1.8rem,3.6vw,2.7rem);line-height:1.08;margin:0 0 .8rem;font-weight:700;color:var(--plum);text-wrap:balance}
h3{font-size:1.2rem;line-height:1.25;margin:0 0 .45rem;font-weight:700;color:var(--plum)}
p{margin:0 0 1rem}
a{color:#a2452e}
a:hover{color:var(--plum)}
a[href^="tel:"]{white-space:nowrap}
:focus-visible{outline:3px solid var(--gold);outline-offset:3px;border-radius:6px}
.wrap{max-width:var(--max);margin:0 auto;padding:0 max(4vw,18px)}
.skip{position:absolute;left:-999px}.skip:focus{left:1rem;top:1rem;background:#fff;padding:.5rem 1rem;z-index:100}
.eyebrow{display:block;font-size:.8rem;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#97401f;margin-bottom:.7rem}
.lead{font-size:1.15rem;color:var(--muted);max-width:40rem}

/* header */
header.site{position:fixed;inset:0 0 auto;z-index:50;background-image:linear-gradient(180deg,rgba(44,29,79,.55),rgba(44,29,79,0));background-origin:border-box;transition:background .25s,border-color .25s;border-bottom:1px solid transparent}
header.site .wrap{display:flex;align-items:center;justify-content:space-between;gap:1rem;height:72px}
.brand{display:flex;align-items:center;gap:10px;color:#fff;text-decoration:none;font-weight:800;font-size:1.15rem}
.brand svg{width:40px;height:40px;flex:none}
.nav{display:flex;align-items:center;gap:1.6rem}
.nav ul{display:flex;gap:1.5rem;list-style:none;margin:0;padding:0}
.nav ul a{color:rgba(255,255,255,.92);text-decoration:none;font-weight:600;font-size:.97rem}
.nav ul a:hover,.nav ul a[aria-current=page]{color:#fff;box-shadow:inset 0 -2px var(--gold)}
header.site.solid{background:rgba(252,248,242,.95);background-image:none;-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);border-bottom-color:var(--line)}
header.site.solid .brand{color:var(--plum)}
header.site.solid .nav ul a{color:var(--muted)}
header.site.solid .nav ul a:hover,header.site.solid .nav ul a[aria-current=page]{color:var(--plum)}
header.site.solid .menu-btn{color:var(--plum);border-color:var(--line)}
.menu-btn,.back-btn,.call-btn{flex:none;width:44px;height:44px;border-radius:50%;align-items:center;justify-content:center;color:#fff}
.call-btn{border:1.5px solid rgba(255,255,255,.55)}
.back-btn:hover,.call-btn:hover{color:inherit}
header.site.solid .back-btn,header.site.solid .call-btn{color:var(--plum);border-color:var(--line)}
.menu-btn{display:none;width:48px;height:48px;border-radius:50%;border:1.5px solid rgba(255,255,255,.55);background:transparent;color:#fff;align-items:center;justify-content:center;cursor:pointer}

/* buttons */
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;white-space:nowrap;padding:14px 24px;border-radius:999px;font-weight:700;font-size:1rem;text-decoration:none;border:2px solid transparent;transition:transform .15s,background .15s,color .15s}
.btn:hover{transform:translateY(-2px)}
.btn-gold{background:var(--gold);color:var(--deep)}
.btn-gold:hover{background:#ffd06a;color:var(--deep)}
.btn-ghost{border-color:rgba(255,255,255,.7);color:#fff;background:rgba(44,29,79,.18)}
.btn-ghost:hover{background:#fff;color:var(--plum)}
.btn-dark{background:var(--plum);color:#fff}
.btn-dark:hover{background:var(--plum2);color:#fff}
.btn-line{border-color:var(--plum);color:var(--plum)}
.btn-line:hover{background:var(--plum);color:#fff}
.btn-sm{padding:10px 18px;font-size:.95rem}
.btns{display:flex;flex-wrap:wrap;gap:12px;margin-top:1.6rem}

/* hero */
.hero{position:relative;color:#fff;overflow:hidden;background:var(--deep);isolation:isolate}
.hero .scene{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;display:block;z-index:-2;transform-origin:78% 70%;animation:gs-zoom 24s ease-out both}
.hero::after{content:"";position:absolute;inset:0;z-index:-1;background:linear-gradient(90deg,rgba(44,29,79,.82) 0%,rgba(44,29,79,.55) 45%,rgba(44,29,79,.05) 80%),linear-gradient(0deg,rgba(44,29,79,.55),rgba(44,29,79,0) 35%)}
.hero .wrap{padding-top:150px;padding-bottom:110px;min-height:min(92vh,820px);display:flex;flex-direction:column;justify-content:center}
.hero .copy{max-width:640px;display:flex;flex-direction:column}
.hero h1{color:#fff}
.hero h1 span{color:var(--gold)}
.hero .lead{color:rgba(255,255,255,.92);font-size:1.2rem}
.pill{display:inline-flex;align-items:center;gap:8px;align-self:flex-start;padding:7px 15px;border-radius:999px;background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.3);font-weight:600;font-size:.9rem;margin-bottom:1.3rem;-webkit-backdrop-filter:blur(6px);backdrop-filter:blur(6px)}
.pill i{width:8px;height:8px;border-radius:50%;background:var(--gold);display:block}
.trust{display:flex;flex-wrap:wrap;gap:10px;margin:1.8rem 0 0;padding:0;list-style:none}
.trust li{padding:8px 14px;border-radius:999px;background:rgba(44,29,79,.35);border:1px solid rgba(255,255,255,.22);font-size:.9rem;font-weight:600}
.page-hero .wrap{min-height:0;padding-top:140px;padding-bottom:84px}
.page-hero h1{font-size:clamp(2.2rem,5vw,3.4rem)}
@keyframes gs-zoom{from{transform:scale(1.08)}to{transform:scale(1)}}

/* sections */
main>section{padding:clamp(64px,8vw,110px) 0}
.sand{background:#f6ece0}
.dark{background:var(--night);color:#f3edfa}
.dark h2,.dark h3{color:#fff}
.dark .lead{color:#e4daf1}
.dark .eyebrow{color:var(--gold)}
.head{max-width:44rem;margin-bottom:2.6rem}
.two{display:grid;gap:clamp(28px,5vw,64px);grid-template-columns:minmax(0,1fr)}
@media(min-width:860px){.two{grid-template-columns:minmax(0,1.1fr) minmax(0,.9fr);align-items:center}.two.top{align-items:start}}
.grid{display:grid;gap:18px;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr))}
.card{background:var(--card);border:1px solid var(--line);border-radius:var(--r);padding:26px;box-shadow:0 18px 40px -30px rgba(70,51,111,.35)}
.card p:last-child{margin:0}
.g2{grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr))}
.shot{margin:0}
.shot img{width:100%;height:auto;display:block;border-radius:28px;box-shadow:0 40px 80px -40px rgba(70,51,111,.6)}
@media(min-width:860px){.shot img{aspect-ratio:3/4;object-fit:cover;object-position:35% 50%}}
.icon{width:48px;height:48px;border-radius:14px;display:grid;place-items:center;background:var(--gold-l);color:#b4532f;margin-bottom:16px}
.icon svg{width:24px;height:24px}
.steps{display:grid;gap:18px;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));padding:0;margin:0;list-style:none}
.steps.five{grid-template-columns:repeat(auto-fit,minmax(min(100%,200px),1fr))}
.steps li{background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.12);border-radius:var(--r);padding:26px}
.steps .num{display:block;font-size:2.6rem;font-weight:800;line-height:1;color:var(--gold);margin-bottom:14px}
.steps h3{color:var(--gold)}
.steps p{margin:0;color:#ece4f6}

/* price */
.price{position:relative;border-radius:28px;padding:34px;background:linear-gradient(160deg,#fff 0%,#fff 55%,var(--gold-l) 100%);border:1px solid var(--line);border-top:6px solid var(--gold);box-shadow:0 34px 70px -40px rgba(70,51,111,.55)}
.price .amt{font-family:Sora,sans-serif;font-weight:800;font-size:clamp(3.4rem,7vw,4.6rem);line-height:1;color:var(--plum);letter-spacing:-.04em}
.price .amt small{font-size:1.1rem;font-weight:600;color:var(--muted);letter-spacing:0;margin-left:6px}
.price ul{list-style:none;padding:0;margin:1.2rem 0 1.4rem;display:grid;gap:8px}
.price li{padding-left:28px;position:relative}
.price li:before{content:"";position:absolute;left:0;top:.3em;width:18px;height:18px;border-radius:50%;background:var(--gold) url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 16'%3E%3Cpath d='M4 8.3l2.6 2.5L12 5.5' fill='none' stroke='%232c1d4f' stroke-width='2' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E") center/16px no-repeat}
.tag{display:inline-block;padding:5px 12px;border-radius:999px;background:var(--plum);color:#fff;font-size:.8rem;font-weight:700;margin-bottom:14px}

/* darlene */
.portrait{position:relative;max-width:460px;width:100%;justify-self:center}
.portrait img{width:100%;height:auto;display:block;border-radius:30px;box-shadow:0 40px 80px -40px rgba(70,51,111,.6)}
.portrait .badge{position:absolute;left:-14px;bottom:28px;background:#fff;border-radius:18px;padding:14px 18px;box-shadow:0 20px 40px -20px rgba(70,51,111,.5);font-weight:700;color:var(--plum);font-family:Sora,sans-serif;line-height:1.25}
.portrait .badge small{display:block;font-family:"Plus Jakarta Sans",sans-serif;font-weight:600;color:var(--muted);font-size:.85rem}
.chips{display:flex;flex-wrap:wrap;gap:8px;padding:0;margin:1rem 0 1.2rem;list-style:none}
.chips li{padding:7px 13px;border-radius:999px;background:#fff;border:1px solid var(--line);font-size:.9rem;font-weight:600;color:var(--plum)}
.iglink{display:inline-flex;align-items:center;gap:.5rem;font-weight:600}
.ig{width:1.15em;height:1.15em;flex:none}

/* gifts */
.gift.hl{background:var(--plum);border-color:var(--plum);color:#f3edfa}
.gift.hl h3{color:var(--gold)}
.gift.hl .icon{background:rgba(245,189,69,.16);color:var(--gold)}

.mosaic{display:grid;gap:14px;grid-template-columns:repeat(4,minmax(0,1fr));grid-template-rows:repeat(2,minmax(0,230px))}
.mosaic figure{position:relative;margin:0;border-radius:22px;overflow:hidden;background:#3a2a60}
.mosaic img{width:100%;height:100%;object-fit:cover;display:block;transition:transform .6s}
.mosaic figure:hover img{transform:scale(1.04)}
.mosaic figcaption{position:absolute;left:0;right:0;bottom:0;padding:28px 16px 12px;background:linear-gradient(0deg,rgba(44,29,79,.85),rgba(44,29,79,0));color:#fff;font-weight:600;font-size:.92rem}
.m-tall{grid-row:span 2}.m-wide{grid-column:span 2}.m-r{grid-column:4;grid-row:1/span 2}
@media(max-width:760px){.mosaic{grid-template-columns:repeat(2,minmax(0,1fr));grid-template-rows:none;grid-auto-rows:minmax(0,auto)}.m-tall,.m-r{grid-row:auto;grid-column:auto;aspect-ratio:3/4}.m-wide{grid-column:1/-1;aspect-ratio:16/9}.mosaic figure.m-r{grid-row:1;grid-column:2}}
.quote{margin:0;display:flex;flex-direction:column;justify-content:space-between;gap:22px;background:rgba(255,255,255,.05);border:1px solid rgba(255,255,255,.12);border-radius:var(--r);padding:28px}
.quote blockquote{margin:0;font-family:Sora,sans-serif;font-weight:600;font-size:1.35rem;line-height:1.35;letter-spacing:-.01em;color:#fff}
.quote figcaption{font-weight:700;color:var(--gold)}
.quote figcaption small{display:block;font-weight:500;color:#e4daf1;font-size:.88rem}
.quote.ask{border-style:dashed;gap:8px;justify-content:flex-start}
.quote.ask p{margin:0}
.dark .iglink{color:#f8d48a}
.fine{margin:1.4rem 0 0;font-size:.9rem;color:#cfc2e4}
.room{display:grid;gap:18px;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr))}
.room.one{margin-top:18px}
.room figure{position:relative;margin:0;border-radius:24px;overflow:hidden}
.room img{width:100%;height:auto;display:block}
.room.one img{max-height:480px;object-fit:cover}
.room figcaption{position:absolute;left:0;right:0;bottom:0;padding:40px 20px 16px;background:linear-gradient(0deg,rgba(44,29,79,.88),rgba(44,29,79,0));color:#fff;font-weight:600}
/* towns */
.towns{display:flex;flex-wrap:wrap;gap:12px;padding:0;margin:0;list-style:none}
.towns a{display:flex;align-items:center;gap:10px;padding:14px 20px;border-radius:16px;background:#fff;border:1px solid var(--line);text-decoration:none;color:var(--plum);font-family:Sora,sans-serif;font-weight:700;transition:transform .15s,border-color .15s}
.towns a:hover{transform:translateY(-2px);border-color:var(--ember)}
.towns a i{width:9px;height:9px;border-radius:50%;background:var(--ember)}
.towns a small{font-family:"Plus Jakarta Sans",sans-serif;font-weight:600;color:var(--muted);font-size:.85rem}

/* faq */
.faq{max-width:820px;margin:0 auto}
.faq details{border-bottom:1px solid var(--line);padding:20px 0}
.faq summary{list-style:none;cursor:pointer;display:flex;justify-content:space-between;gap:16px;align-items:center;font-weight:700;font-size:1.1rem;color:var(--plum)}
.faq summary::-webkit-details-marker{display:none}
.faq summary:after{content:"+";flex:none;width:34px;height:34px;border-radius:50%;display:grid;place-items:center;background:var(--gold-l);color:var(--plum);font-size:1.3rem;font-weight:600;transition:transform .2s}
.faq details[open] summary:after{transform:rotate(45deg);background:var(--gold)}
.faq details p{margin:.8rem 0 0;color:var(--muted);max-width:44rem}

/* cta */
.cta{background:linear-gradient(165deg,#6b50a9 0%,#553d8d 100%);color:#fff}
.cta h2{color:#fff}
.cta .eyebrow{color:var(--gold)}
.cta .lead{color:rgba(255,255,255,.9)}
.cta .card{background:rgba(255,255,255,.1);border-color:rgba(255,255,255,.22);color:#fff;box-shadow:none}
.cta .card h3{color:var(--gold)}
.note{font-size:.95rem;color:var(--muted);border-left:4px solid var(--gold);background:#fff;padding:16px 20px;border-radius:0 14px 14px 0;margin:0}
.check{list-style:none;padding:0;margin:0 0 1rem}
.check li{padding-left:28px;position:relative;margin:.45rem 0}
.check li:before{content:"";position:absolute;left:0;top:.55em;width:12px;height:12px;border-radius:50%;background:var(--ember)}
.list-steps{list-style:none;padding:0;margin:0;display:grid;gap:14px;counter-reset:n}
.list-steps li{counter-increment:n;display:grid;grid-template-columns:44px minmax(0,1fr);gap:14px;background:#fff;border:1px solid var(--line);border-radius:18px;padding:18px}
.list-steps li:before{content:counter(n,decimal-leading-zero);font-family:Sora,sans-serif;font-weight:800;color:#b4532f;font-size:1.3rem}
.list-steps strong{display:block;color:var(--plum);font-family:Sora,sans-serif}

/* footer */
footer{background:var(--deep);color:#d9cfe8;font-size:.95rem}
footer .wrap{display:grid;gap:28px;grid-template-columns:repeat(auto-fit,minmax(min(100%,210px),1fr));padding-top:64px;padding-bottom:40px}
footer h2{font-size:1.05rem;color:#fff;margin:0 0 .7rem}
footer p{margin:0 0 .5rem}
footer a{color:#f8d48a}
footer .brand{color:#fff;margin-bottom:.8rem}
.legal{border-top:1px solid rgba(255,255,255,.1);padding:20px max(4vw,18px) 24px;text-align:center;font-size:.85rem;color:#cfc2e4}
.legal a{color:#f8d48a}
.tabs,.back-btn,.call-btn{display:none}

/* phone menu */
dialog.menu{width:100%;height:100%;max-width:none;max-height:none;margin:0;border:0;padding:20px max(5vw,18px) 32px;background:var(--night);color:#fff}
dialog.menu::backdrop{background:var(--night)}
dialog.menu[open]{display:flex;flex-direction:column}
.menu-top{display:flex;justify-content:space-between;align-items:center;height:52px}
.menu-top .menu-btn{display:inline-flex}
dialog.menu nav{display:flex;flex-direction:column;margin-top:28px}
dialog.menu nav a{color:#fff;text-decoration:none;font-family:Sora,sans-serif;font-weight:700;font-size:clamp(1.6rem,7.6vw,2.3rem);letter-spacing:-.02em;padding:12px 0;border-bottom:1px solid rgba(255,255,255,.13)}
.menu-cta{margin-top:auto;display:grid;gap:12px;padding-top:24px}

@media(max-width:900px){
 .nav ul,.nav>.btn{display:none}
 .menu-btn{display:inline-flex}
 .call-btn{display:inline-flex;text-decoration:none}
 .nav{gap:8px}
 .menu-btn{width:44px;height:44px}
 .back-btn{display:inline-flex;margin-right:-4px}
 .inner .site .brand svg{display:none}
 .site .brand{margin-right:auto;font-size:1.05rem;line-height:1.12}
 header.site .wrap{gap:12px;height:66px}
 .tabs{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));position:fixed;left:0;right:0;bottom:0;z-index:40;padding:7px max(6px,calc(50vw - 280px)) calc(7px + env(safe-area-inset-bottom));background:rgba(252,248,242,.97);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);border-top:1px solid var(--line)}
 .tabs a{display:flex;flex-direction:column;align-items:center;gap:3px;padding:1px 0;text-decoration:none;color:var(--muted);font-size:.75rem;line-height:1.3;font-weight:600;-webkit-tap-highlight-color:transparent}
 .tabs i{display:grid;place-items:center;width:52px;height:30px;border-radius:999px;transition:background .2s,transform .12s}
 .tabs a:active i{transform:scale(.92)}
 .tabs svg{width:22px;height:22px}
 .tabs a[aria-current]{color:var(--plum);font-weight:700}
 .tabs a[aria-current] i{background:#f4dfc4}
 .tabs .t-book{color:var(--plum);font-weight:700}
 .tabs .t-book i{background:var(--gold);color:var(--deep)}
 .tabs .t-book[aria-current] i{background:var(--plum);color:var(--gold)}
 body{padding-bottom:calc(66px + env(safe-area-inset-bottom))}
}
@media(max-width:600px){
 body{font-size:16px}
 .hero::after{background:linear-gradient(0deg,rgba(44,29,79,.92) 0%,rgba(44,29,79,.62) 55%,rgba(44,29,79,.3) 100%)}
 .hero .wrap{padding-top:118px;padding-bottom:60px;min-height:0}
 .hero .btn{width:100%}
 .portrait .badge{left:12px}
 .price{padding:26px}
}

/* phones: swipe rows and compact lists */
@media(max-width:700px){
 main>section{padding:56px 0}
 main>section.hero{padding:0}
 .hero .wrap{padding-top:clamp(84px,14vh,132px);padding-bottom:56px;min-height:0}
 .pill{font-size:clamp(.76rem,3.35vw,.9rem);padding:6px 13px;margin-bottom:1rem}
 .page-hero .wrap{padding-top:104px;padding-bottom:40px}
 .hero .btns{gap:10px;margin-top:1.1rem}
 .trust{gap:8px;margin-top:1.2rem}
 .trust li{padding:6px 12px;font-size:.85rem}
 .head{margin-bottom:1.6rem}
 .swipe{display:flex;gap:12px;overflow-x:auto;scroll-snap-type:x mandatory;overscroll-behavior-x:contain;margin-inline:calc(-1*max(4vw,18px));padding:4px max(4vw,18px) 10px;scroll-padding-inline:max(4vw,18px);scrollbar-width:none}
 .swipe::-webkit-scrollbar{display:none}
 .swipe>*{flex:0 0 80%;scroll-snap-align:start}
 .swipe .card,.swipe>li{padding:22px}
 .swipe.room>*{flex-basis:86%}
 .swipe.mosaic{height:334px}
 .swipe.mosaic figure{height:320px;aspect-ratio:auto}
 .swipe.mosaic .m-tall{flex-basis:64%}
 .swipe.mosaic .m-wide{flex-basis:84%}
 .swipe.towns{flex-wrap:nowrap}
 .swipe.towns>li{flex-basis:auto;padding:0}
 .swipe.towns a{flex-direction:column;align-items:flex-start;gap:4px;padding:16px 20px;white-space:nowrap}
 .towns.rows{display:block;background:#fff;border:1px solid var(--line);border-radius:var(--r);overflow:hidden}
 .towns.rows li+li{border-top:1px solid var(--line)}
 .towns.rows a{border:0;border-radius:0;padding:17px 18px}
 .towns.rows a:hover{transform:none}
 .towns.rows small{margin-left:auto}
 .towns.rows a:after{content:"";flex:none;width:8px;height:8px;border:solid var(--ember);border-width:2.5px 2.5px 0 0;transform:rotate(45deg)}
}
@media(max-width:900px) and (prefers-reduced-motion:no-preference){
 @view-transition{navigation:auto}
 header.site{view-transition-name:gs-head}
 .tabs{view-transition-name:gs-tabs}
 ::view-transition-group(gs-head),::view-transition-group(gs-tabs){z-index:2}
 ::view-transition-old(root){animation:gs-out .18s ease-in both}
 ::view-transition-new(root){animation:gs-in .28s ease-out both}
 html:active-view-transition-type(back)::view-transition-old(root){animation-name:gs-out-b}
 html:active-view-transition-type(back)::view-transition-new(root){animation-name:gs-in-b}
}
@keyframes gs-out{to{opacity:0;transform:translateX(-24px)}}
@keyframes gs-in{from{opacity:0;transform:translateX(36px)}}
@keyframes gs-out-b{to{opacity:0;transform:translateX(24px)}}
@keyframes gs-in-b{from{opacity:0;transform:translateX(-36px)}}

/* fade in where supported; content is always visible otherwise */
@keyframes gs-rise{from{opacity:0;transform:translateY(24px)}to{opacity:1;transform:none}}
@supports (animation-timeline:view()){
 main>section:not(.hero) .wrap>*{animation:gs-rise linear both;animation-timeline:view();animation-range:entry 0% entry 30%}
}
/* the first section is often already on screen, so it never starts faded */
main>.hero+section .wrap>*{animation:none}
/* DUSK: the page is one long sunset, violet at the top to desert red at the bottom. No white sections. */
:root{--deep:#2a1842;--night:#35224f;--plum:#4a2a5c;--plum2:#6a3f7c;--ink:#f3ebf7;--muted:#dccfe4;--line:rgba(255,255,255,.16);--bg:#21112f;--card:rgba(255,255,255,.08);--gold-l:rgba(245,189,69,.16)}
main{background:linear-gradient(180deg,#35224f 0%,#43285a 30%,#5a2c54 58%,#6e2d4b 82%,#7a3842 100%)}
main>section:not(.hero){background:none;color:var(--ink)}
main>section.dark,main>section.sand{background:rgba(26,10,36,.24)}
main>section.cta{background:rgba(26,10,36,.12)}
h2,h3,.price .amt,.faq summary,.list-steps strong,.towns a,.chips li,.portrait .badge{color:#fff}
.lead,.faq details p,.price .amt small,.towns a small,.portrait .badge small{color:var(--muted)}
.eyebrow,.steps h3,.gift.hl h3,.cta .card h3,.list-steps li:before{color:var(--gold)}
main a:not(.btn),footer a{color:#f8d48a}
main a:not(.btn):hover{color:#fff}
.card,.list-steps li,.towns a,.chips li,.note{background:var(--card);box-shadow:none}
.price{background:linear-gradient(160deg,rgba(255,255,255,.13),rgba(245,189,69,.13));border-color:var(--line);border-top-color:var(--gold);box-shadow:0 34px 70px -40px rgba(0,0,0,.6)}
.tag{background:rgba(245,189,69,.18);color:#ffdf96}
.gift.hl{background:rgba(245,189,69,.14);border-color:rgba(245,189,69,.5)}
.icon{color:var(--gold)}
.portrait .badge{background:#3a2352}
.faq summary:after{background:rgba(245,189,69,.18);color:var(--gold)}
.faq details[open] summary:after{color:var(--deep)}
.btn-dark{background:var(--gold);color:var(--deep)}.btn-dark:hover{background:#ffd06a;color:var(--deep)}
.btn-line{border-color:rgba(255,255,255,.7);color:#fff}.btn-line:hover{background:#fff;color:var(--plum)}
.towns.rows{background:var(--card)}.towns.rows a{background:none}
footer{background:#21112f}
header.site.solid{background:rgba(42,24,66,.94);border-bottom-color:var(--line)}
header.site.solid .brand,header.site.solid .menu-btn,header.site.solid .back-btn,header.site.solid .call-btn,header.site.solid .nav ul a:hover,header.site.solid .nav ul a[aria-current=page]{color:#fff}
header.site.solid .menu-btn,header.site.solid .call-btn{border-color:rgba(255,255,255,.4)}
header.site.solid .nav ul a{color:#e6dcef}
@media(max-width:900px){
 .tabs{background:rgba(42,24,66,.97);border-top-color:var(--line)}
 .tabs a{color:#cfc0da}
 .tabs a[aria-current],.tabs .t-book{color:#fff}
 .tabs a[aria-current] i{background:rgba(255,255,255,.18)}
 .tabs .t-book i{background:var(--gold);color:var(--deep)}
 .tabs .t-book[aria-current] i{background:#fff;color:var(--plum)}
}
@media(prefers-reduced-motion:reduce){*,*:before,*:after{animation:none!important;transition:none!important}}
"""

IGICON = '<svg class="ig" viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="12" r="4" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="17.3" cy="6.7" r="1.2" fill="currentColor"/></svg>'

LOGO = """<svg viewBox="0 0 64 64" aria-hidden="true"><defs><linearGradient id="lg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f2b84b"/><stop offset="1" stop-color="#e8964a"/></linearGradient></defs><circle cx="32" cy="32" r="31" fill="#2c1d4f"/><path d="M14 38a18 18 0 0 1 36 0z" fill="url(#lg)"/><g stroke="#f2b84b" stroke-width="2.4" stroke-linecap="round"><path d="M32 13v5M18 18l3 3.5M46 18l-3 3.5M10 29h4.5M54 29h-4.5"/></g><path d="M6 44h52" stroke="#c9787a" stroke-width="3" stroke-linecap="round"/><path d="M14 50h36" stroke="#c9787a" stroke-width="2.4" stroke-linecap="round" opacity=".7"/></svg>"""

# Footer copy needs its own gradient id: the header logo is hidden on inner pages on phones
LOGO2 = LOGO.replace('id="lg"', 'id="lg2"').replace("url(#lg)", "url(#lg2)")

# Layered golden-hour scene over the T or C mesas (stands in for a hero photo)
SCENE = """<svg class="scene" viewBox="0 0 1600 900" preserveAspectRatio="xMaxYMax slice" aria-hidden="true">
<defs>
<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2c1d4f"/><stop offset=".32" stop-color="#5d4397"/><stop offset=".55" stop-color="#9c4458"/><stop offset=".72" stop-color="#e2774a"/><stop offset=".86" stop-color="#f6b54a"/><stop offset="1" stop-color="#fbd77c"/></linearGradient>
<radialGradient id="glow" cx="1250" cy="610" r="520" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="#fff2c4" stop-opacity=".95"/><stop offset=".18" stop-color="#ffd36e" stop-opacity=".75"/><stop offset=".5" stop-color="#f39a4c" stop-opacity=".25"/><stop offset="1" stop-color="#f39a4c" stop-opacity="0"/></radialGradient>
<linearGradient id="m1" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#7b3456"/><stop offset="1" stop-color="#5a2648"/></linearGradient>
<linearGradient id="m2" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#4a1f42"/><stop offset="1" stop-color="#321636"/></linearGradient>
<linearGradient id="m3" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#3b2a66"/><stop offset="1" stop-color="#2c1d4f"/></linearGradient>
<linearGradient id="river" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#f6b54a" stop-opacity="0"/><stop offset=".55" stop-color="#ffd98a" stop-opacity=".85"/><stop offset="1" stop-color="#f6b54a" stop-opacity=".1"/></linearGradient>
</defs>
<rect width="1600" height="900" fill="url(#sky)"/>
<g fill="#fff" opacity=".55"><circle cx="120" cy="70" r="1.4"/><circle cx="260" cy="140" r="1"/><circle cx="420" cy="60" r="1.6"/><circle cx="560" cy="180" r="1"/><circle cx="690" cy="90" r="1.2"/><circle cx="840" cy="40" r="1"/><circle cx="980" cy="120" r="1.3"/><circle cx="1180" cy="70" r="1"/><circle cx="1330" cy="150" r="1.5"/><circle cx="1490" cy="60" r="1"/><circle cx="350" cy="250" r=".9"/><circle cx="760" cy="260" r=".9"/><circle cx="1450" cy="250" r=".9"/></g>
<rect width="1600" height="900" fill="url(#glow)"/>
<circle cx="1250" cy="610" r="92" fill="#fff0bd"/>
<g fill="none" stroke="#ffe3a0" stroke-linecap="round" opacity=".32"><path d="M760 360c140-28 260-30 420-6" stroke-width="3"/><path d="M880 410c110-18 200-16 330 2" stroke-width="2"/><path d="M1260 330c90-14 170-10 260 8" stroke-width="2.5"/></g>
<path d="M0 640 L90 600 L180 612 L260 560 L330 566 L380 530 L470 528 L520 560 L610 572 L700 548 L780 560 L860 590 L960 600 L1040 618 L1120 646 L1200 640 L1290 616 L1380 628 L1480 602 L1600 618 V900 H0Z" fill="url(#m1)" opacity=".94"/>
<path d="M0 700 L120 676 L210 690 L300 660 L420 668 L520 636 L560 610 C600 590 660 586 700 606 C740 620 770 650 800 664 L900 676 L1000 690 L1120 682 L1240 700 L1360 672 L1460 682 L1600 664 V900 H0Z" fill="url(#m2)"/>
<path d="M0 780 L160 760 L320 772 L480 748 L640 770 L820 756 L1000 776 L1180 760 L1360 778 L1600 758 V900 H0Z" fill="url(#m3)"/>
<path d="M560 742 C760 726 980 730 1600 712 L1600 724 C1000 744 760 742 560 752Z" fill="url(#river)"/>
<path d="M0 838 C300 820 560 850 860 834 C1160 818 1400 844 1600 828 V900 H0Z" fill="#160c1b"/>
</svg>"""

PHOTOS = {
    # key: (large width, object-position, alt)
    "golden": (1536, "62% 84%", "Golden sunset over the mountains in Truth or Consequences, New Mexico"),
    "red": (1600, "55% 70%", "Pink and orange sunset over rooftops and a palm tree in Truth or Consequences"),
    "sundog": (1600, "70% 50%", "The sun and a sun dog in a wispy sky over Truth or Consequences"),
    "plains": (1600, "50% 62%", "Golden grassland and distant mountains under a big sky near Truth or Consequences"),
}


def photo(key):
    w, pos, alt = PHOTOS[key]
    return (f'<picture><source type="image/webp" srcset="/img/hero-{key}-800.webp 800w, /img/hero-{key}-{w}.webp {w}w" sizes="100vw">'
            f'<img class="scene" src="/img/hero-{key}.jpg" alt="{alt}" width="1200" height="900" fetchpriority="high" decoding="async" style="object-position:{pos}"></picture>')


SVG = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
ICONS = {
    "moon": SVG + '<path d="M20 14.5A8 8 0 1 1 9.5 4a6.5 6.5 0 0 0 10.5 10.5z"/></svg>',
    "feather": SVG + '<path d="M20 4c-6 0-12 4-13 12l-3 4"/><path d="M7 16c5 0 9-3 10-8"/><path d="M10 12h5"/></svg>',
    "wave": SVG + '<path d="M3 15c2.5 0 2.5-2 5-2s2.5 2 5 2 2.5-2 5-2 2.5 2 3 2"/><path d="M8 9c0-2 1-3 1-5M12 9c0-2 1-3 1-5M16 9c0-2 1-3 1-5"/></svg>',
    "heart": SVG + '<path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/></svg>',
    "gift": SVG + '<rect x="3" y="9" width="18" height="12" rx="2"/><path d="M3 13h18M12 9v12M12 9C10 5 6.5 5 7 8s5 1 5 1 4 2 5-1-5-3-5 1"/></svg>',
    "punch": SVG + '<rect x="3" y="6" width="18" height="12" rx="2.5"/><circle cx="8" cy="12" r="1.6"/><circle cx="12" cy="12" r="1.6"/><circle cx="16" cy="12" r="1.6"/></svg>',
    "friends": SVG + '<circle cx="9" cy="8" r="3.2"/><path d="M3 20c0-3.3 2.7-6 6-6s6 2.7 6 6"/><path d="M16 4.5a3.2 3.2 0 0 1 0 6.3M21 20c0-2.8-1.7-5-4.2-5.8"/></svg>',
    "spring": SVG + '<path d="M4 18c3 0 3-2 6-2s3 2 6 2 3-2 4-2"/><path d="M8 12c-1-2 1-3 0-5M12 12c-1-2 1-3 0-5M16 12c-1-2 1-3 0-5"/></svg>',
    "lake": SVG + '<path d="M3 17h18"/><path d="M6 13l4-6 3 4 2-2 3 4"/><path d="M5 20h14"/></svg>',
    "star": SVG + '<path d="M12 3l2.6 5.6 6 .7-4.5 4.1 1.2 6L12 16.6 6.7 19.4l1.2-6L3.4 9.3l6-.7z"/></svg>',
}


def icon(name):
    return f'<span class="icon">{ICONS[name]}</span>'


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


def hero(h1, lead, pill="Reiki Master · Truth or Consequences, NM", extra="", page=True, img="red"):
    return f"""<section class="hero{' page-hero' if page else ''}">{photo(img)}<div class="wrap"><div class="copy">
<span class="pill"><i></i>{pill}</span>
<h1>{h1}</h1>
<p class="lead">{lead}</p>{extra}
</div></div></section>"""


BOOK_BTN = f'<a class="btn btn-gold" href="tel:{TEL}">Call to book {PHONE}</a>'


def cta(title="Ready to rest?", text="Call Alissa &amp; Company Spa and ask for a Reiki session with Darlene."):
    return f"""<section class="cta"><div class="wrap two">
<div><span class="eyebrow">Book a session</span><h2>{title}</h2><p class="lead">{text}</p>
<div class="btns">{BOOK_BTN}<a class="btn btn-ghost" href="{MAP}" rel="noopener">Get directions</a></div></div>
<div class="card"><h3>Alissa &amp; Company Spa</h3><p>{ADDR}<br>{CITY}, {STATE} {ZIP}</p><p>30 minutes · ${PRICE} · Monday–Sunday, times vary</p></div>
</div></section>"""


# Vercel Web Analytics (enabled on the project Dec 30, 2026; billed against the Pro plan's included credit)
ANALYTICS = ('<script>window.va=window.va||function(){(window.vaq=window.vaq||[]).push(arguments)};</script>'
             '<script defer src="/_vercel/insights/script.js"></script>')


def _ti(d):
    return f'<svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">{d}</svg>'


BACK_I = _ti('<path d="M15 5l-7 7 7 7"/>').replace("<svg ", '<svg width="26" height="26" ')
CALL_I = _ti('<path d="M6.5 3.5h3l1.5 4-2 1.5a12 12 0 0 0 6 6l1.5-2 4 1.5v3a2 2 0 0 1-2.2 2A17 17 0 0 1 4.5 5.7a2 2 0 0 1 2-2.2z"/>').replace("<svg ", '<svg width="21" height="21" ')
# Phone tab bar (900px and under): (path, label, icon)
TABS = [
    ("/", "Home", _ti('<path d="M4 11l8-7 8 7v8a1 1 0 0 1-1 1h-4v-6H9v6H5a1 1 0 0 1-1-1z"/>')),
    ("/sessions/", "Sessions", _ti('<path d="M12 19c-3-2-4.200-4.600-4.200-7S9.500 6.500 12 4.500c2.500 2 4.200 5.100 4.200 7.500S15 17 12 19z"/><path d="M7.700 10.200C6 9.300 4.300 9 2.800 9.200c.2 5.500 4 9.300 9.200 9.800 5.200-.5 9-4.300 9.200-9.800-1.500-.2-3.200.1-4.900 1"/>')),
    ("/about/", "About", _ti('<circle cx="12" cy="8" r="4"/><path d="M4.500 20c.8-3.800 3.700-6 7.500-6s6.700 2.200 7.500 6"/>')),
    ("/visiting/", "Visit", _ti('<path d="M12 21s-7-6.200-7-11.500a7 7 0 0 1 14 0C19 14.800 12 21 12 21z"/><circle cx="12" cy="9.500" r="2.500"/>')),
    ("/book/", "Book", _ti('<rect x="4" y="5.500" width="16" height="14.500" rx="2.500"/><path d="M4 10h16M8.500 3.500v4M15.500 3.500v4M9 15l2.200 2 3.800-3.800"/>')),
]


def tabs_html(path):
    out = ""
    for h, t, ic in TABS:
        cur = ' aria-current="page"' if h == path else ' aria-current="true"' if h != "/" and path.startswith(h) else ""
        out += f'<a href="{h}"{" class=t-book" if t == "Book" else ""}{cur}><i>{ic}</i>{t}</a>'
    return f'<nav class="tabs" aria-label="Tabs">{out}</nav>'


# Going back slides the other way
REVEAL = '<script>addEventListener("pagereveal",function(e){var a=window.navigation&&navigation.activation;if(e.viewTransition&&e.viewTransition.types&&a&&a.navigationType=="traverse"&&a.from&&a.entry.index<a.from.index)e.viewTransition.types.add("back")});</script>'


def page(path, title, desc, body, extra_ld=None):
    navs = "".join(
        f'<li><a href="{h}"{" aria-current=page" if h == path else ""}>{t}</a></li>' for h, t in NAV)
    ld = [schema()] + ([extra_ld] if extra_ld else [])
    ldjs = "".join(f'<script type="application/ld+json">{json.dumps(x)}</script>' for x in ld)
    canon = SITE + path
    body_cls = "" if path == "/" else ' class="inner"'
    back = "" if path == "/" else f'<a class="back-btn" href="{"/visiting/" if path.startswith("/visiting/") and path != "/visiting/" else "/"}" aria-label="Back">{BACK_I}</a>'
    m = re.search(r'srcset="(/img/hero-[^"]+)"', body)
    pre = f'<link rel="preload" as="image" type="image/webp" imagesrcset="{m.group(1)}" imagesizes="100vw" fetchpriority="high">' if m else ""
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{SITE}/img/darlene.jpg">
<meta name="theme-color" content="#2a1842">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/manifest.webmanifest">
<meta name="apple-mobile-web-app-title" content="Sunset Reiki">
<link rel="preload" href="/fonts/sora.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/jakarta.woff2" as="font" type="font/woff2" crossorigin>
{pre}
<style>{CSS}</style>
{REVEAL}
<script src="/site.js?v={VER}" defer></script>
{ANALYTICS}
{ldjs}
</head>
<body{body_cls}>
<a class="skip" href="#main">Skip to content</a>
<header class="site"><div class="wrap">
{back}<a class="brand" href="/">{LOGO}<span>{NAME}</span></a>
<div class="nav"><nav aria-label="Main"><ul>{navs}</ul></nav><a class="btn btn-gold btn-sm" href="tel:{TEL}">{PHONE}</a><a class="call-btn" href="tel:{TEL}" aria-label="Call to book {PHONE}">{CALL_I}</a></div>
</div></header>
<main id="main">
{body}
</main>
<footer>
<div class="wrap">
<div><a class="brand" href="/">{LOGO2}<span>{NAME}</span></a><p>Reiki with Darlene Hanson, Reiki Master, at <a href="{SPA}" rel="noopener">Alissa &amp; Company Spa</a>.</p><p><a class="iglink" href="{IG}" rel="noopener">{IGICON}<span>Instagram {IG_HANDLE}</span></a></p></div>
<div><h2>Visit</h2><p>{ADDR}<br>{CITY}, {STATE} {ZIP}</p><p><a href="{MAP}" rel="noopener">Get directions</a></p><p><a href="/visiting/">Visiting from out of town</a></p></div>
<div><h2>Book</h2><p>Call the spa: <a href="tel:{TEL}">{PHONE}</a></p><p>30-minute session · ${PRICE}</p><p>Monday–Sunday, times vary</p></div>
<div><h2>Pages</h2><p><a href="/sessions/">Sessions</a></p><p><a href="/about/">About Darlene</a></p><p><a href="/faq/">FAQ</a></p><p><a href="/book/">Book</a></p></div>
</div>
<div class="legal">Reiki is a relaxation practice. It does not diagnose or treat any medical condition and is not a substitute for medical care. · &copy; 2026 {NAME} · Website by <a href="https://loticdigital.tech/">Lotic Digital</a></div>
</footer>
{tabs_html(path)}
</body>
</html>
"""


GIFTS = f"""<div class="grid swipe">
<div class="card">{icon("gift")}<h3>Gift certificates</h3><p>Give someone a quiet half hour. Certificates are sold through Alissa &amp; Company Spa and can be used for Reiki with Darlene or any other service at the spa.</p></div>
<div class="card gift hl">{icon("punch")}<h3>Punch card</h3><p>Every session earns a punch. After your 10th visit, your next session is free.</p></div>
<div class="card">{icon("friends")}<h3>Referral rewards</h3><p>Send a friend Darlene's way and earn a 5% referral reward.</p></div>
</div>
<p style="margin-top:1.4rem">Ask about gift certificates, punch cards and referrals when you call the spa at <a href="tel:{TEL}">{PHONE}</a>.</p>"""

STEPS = [
    ("Fill out a short form", "Before every session you'll fill out a brief intake form. Arriving a few minutes early gives you time without rushing."),
    ("Lie down, fully clothed", "You rest on a padded table. Shoes come off; everything else stays on. Tell Darlene about anywhere you'd rather she not touch."),
    ("Gentle hand positions", "Darlene places her hands lightly on, or just above, a series of positions from head to feet. No massage, no pressure."),
    ("Rest, then take your time", "Close your eyes and breathe. Falling asleep is fine. Afterward, have some water and a few quiet minutes before driving."),
]


def steps_html(cls=""):
    return f'<ol class="steps{cls}">' + "".join(
        f'<li><span class="num">{i:02d}</span><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(STEPS, 1)) + "</ol>"


PRICE_CARD = f"""<div class="price"><span class="tag">One simple option</span>
<h3 style="margin-bottom:.3rem">Reiki session</h3>
<div class="amt">${PRICE}<small>/ 30 minutes</small></div>
<ul><li>With Reiki Master Darlene Hanson</li><li>Fully clothed, light touch or hands-off</li><li>Monday–Sunday, times vary</li><li>Booked through Alissa &amp; Company Spa</li></ul>
<a class="btn btn-dark" href="tel:{TEL}">Call {PHONE}</a></div>"""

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


def faq_list(items):
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in items) + "</div>"


from cities import CITIES


def towns(cls="swipe"):
    return f'<ul class="towns {cls}">' + "".join(
        f'<li><a href="/visiting/{c["slug"]}/"><i></i>{c["name"]} <small>{c["time"].replace("about ", "~")}</small></a></li>' for c in CITIES) + "</ul>"


DAY = f"""<div class="grid swipe">
<div class="card">{icon("spring")}<h3>Soak in the hot springs</h3><p>T or C sits on natural geothermal hot springs, and the historic bathhouse district is a short walk from the spa. A soak before or after Reiki makes a perfect pair.</p></div>
<div class="card">{icon("lake")}<h3>Visit Elephant Butte Lake</h3><p>Elephant Butte Lake State Park, just north of town, is home to New Mexico's largest lake. Walk the shore or catch the sunset over the water.</p></div>
<div class="card">{icon("star")}<h3>Stay for the stars</h3><p>Sierra County has dark, clear skies. Stay the night and finish the day under a sky full of stars.</p></div>
</div>"""

# Client quotes: real clients, approved words and names only. No quotes about pain, injuries or conditions.
REVIEWS = [
    ("I feel real good and I slept real well!", "Mrs. Diaz"),
    ("Felt much better!", "Ruth"),
]


def reviews():
    cards = "".join(f'<figure class="quote"><blockquote>“{q}”</blockquote><figcaption>{n}<small>Client</small></figcaption></figure>' for q, n in REVIEWS)
    if len(REVIEWS) < 3:
        cards += (f'<div class="quote ask"><h3>Been in for a session?</h3><p>Darlene would love to hear how it felt.</p>'
                  f'<p><a class="iglink" href="{IG}" rel="noopener">{IGICON}<span>{IG_HANDLE}</span></a></p></div>')
    return f"""<section class="dark" id="reviews"><div class="wrap">
<div class="head"><span class="eyebrow">Kind words</span><h2>What clients say.</h2></div>
<div class="grid swipe">{cards}</div>
<p class="fine">Shared with permission. Everyone's experience is different.</p>
</div></section>"""


HOME = hero(
    "Rest that feels like <span>golden hour.</span>",
    "Gentle 30-minute Reiki sessions with Reiki Master Darlene Hanson at Alissa &amp; Company Spa in Truth or Consequences.",
    extra=f"""
<div class="btns">{BOOK_BTN}<a class="btn btn-ghost" href="/sessions/">What to expect</a></div>
<ul class="trust"><li>$55 · 30 minutes</li><li>Fully clothed</li><li>About 8 years of practice</li><li>Professionally insured</li></ul>""",
    page=False, img="golden") + f"""

<section><div class="wrap two">
<div><span class="eyebrow">A quiet half hour</span><h2>Nothing to do. Nothing to believe. Just rest.</h2>
<p class="lead">Reiki is a gentle, hands-on (or hands-just-above) practice. You stay fully clothed and rest on a comfortable table while Darlene places her hands lightly at a series of positions from head to feet.</p>
<p>Most people simply feel calm. Some feel warmth, tingling or deep relaxation, and some drift off.</p>
<p><a href="/sessions/">See how a session works &rarr;</a></p></div>
{PRICE_CARD}
</div></section>

<section class="dark"><div class="wrap">
<div class="head"><span class="eyebrow">How a session works</span><h2>Four simple steps.</h2><p class="lead">From the moment you arrive to the drive home.</p></div>
{steps_html(" swipe")}
<div class="room one"><figure><picture><source type="image/webp" sizes="(max-width:900px) 92vw, 1100px" srcset="/img/room-wide-680.webp 680w, /img/room-wide.webp 1100w"><img src="/img/room-wide.jpg" width="1100" height="619" alt="Reiki room with a padded table, blanket, pillows and a glowing salt lamp" loading="lazy"></picture><figcaption>Where you'll rest</figcaption></figure></div>
</div></section>

<section><div class="wrap two">
<div class="portrait"><picture><source srcset="/img/darlene.webp" type="image/webp"><img src="/img/darlene.jpg" width="640" height="800" alt="Darlene Hanson, Reiki Master, smiling" loading="lazy"></picture><span class="badge">Darlene Hanson<small>Reiki Master</small></span></div>
<div><span class="eyebrow">Meet Darlene</span><h2>Reiki found her. Now she shares it.</h2>
<p class="lead">Darlene came across Reiki while researching other healing modalities, and the more she learned, the clearer it became: this was her calling.</p>
<ul class="chips"><li>Reiki Master</li><li>About 8 years of practice</li><li>Trained with Brenda Valencia</li><li>Insured</li></ul>
<p>She sees clients as an independent practitioner at <a href="{SPA}" rel="noopener">Alissa &amp; Company Spa</a>.</p>
<div class="btns"><a class="btn btn-line" href="/about/">Read Darlene's story</a></div></div>
</div></section>

<section class="sand"><div class="wrap two">
<div><div class="head" style="margin-bottom:1.6rem"><span class="eyebrow">Why people come in</span><h2>A break that's just for you.</h2></div>
<div class="grid g2 swipe">
<div class="card">{icon("moon")}<h3>To unwind</h3><p>A quiet break from a busy week, a long drive or a stressful season.</p></div>
<div class="card">{icon("feather")}<h3>To rest deeply</h3><p>Many people say they feel calmer and more settled afterward.</p></div>
<div class="card">{icon("wave")}<h3>Alongside a soak</h3><p>Pair a session with T or C's hot springs for a full day of rest.</p></div>
<div class="card">{icon("heart")}<h3>As a gift to yourself</h3><p>Thirty minutes where nobody needs anything from you.</p></div>
</div></div>
<figure class="shot"><picture><source type="image/webp" srcset="/img/card-butterfly.webp"><img src="/img/card-butterfly.jpg" width="800" height="600" alt="A butterfly on purple vitex blossoms in Truth or Consequences" loading="lazy"></picture></figure>
</div></section>

{reviews()}

<section><div class="wrap">
<div class="head"><span class="eyebrow">Gifts and rewards</span><h2>Share the calm.</h2></div>
{GIFTS}
</div></section>

<section class="dark"><div class="wrap">
<div class="head"><span class="eyebrow">Around Truth or Consequences</span><h2>Desert color, close to home.</h2><p class="lead">Blooms, big skies and open country, all photographed in and around T or C.</p></div>
<div class="mosaic swipe">
<figure class="m-tall"><picture><source type="image/webp" srcset="/img/gal-claret.webp"><img src="/img/gal-claret.jpg" width="600" height="800" alt="Claret cup cactus in bloom in Truth or Consequences" loading="lazy"></picture><figcaption>Claret cup cactus in bloom</figcaption></figure>
<figure class="m-wide"><picture><source type="image/webp" srcset="/img/gal-sundog.webp"><img src="/img/gal-sundog.jpg" width="1000" height="560" alt="The sun and a sun dog in a wispy sky over Truth or Consequences" loading="lazy"></picture><figcaption>A sun dog beside the sun</figcaption></figure>
<figure class="m-wide"><picture><source type="image/webp" srcset="/img/hero-plains-800.webp"><img src="/img/hero-plains.jpg" width="800" height="600" alt="Golden grassland and distant mountains under a big sky near Truth or Consequences" loading="lazy"></picture><figcaption>Open country outside town</figcaption></figure>
<figure class="m-tall m-r"><picture><source type="image/webp" srcset="/img/gal-cholla.webp"><img src="/img/gal-cholla.jpg" width="600" height="800" alt="Cholla cactus blooming against an adobe-colored block wall in Truth or Consequences" loading="lazy"></picture><figcaption>Cholla in bloom</figcaption></figure>
</div>
</div></section>

<section class="sand"><div class="wrap">
<div class="head"><span class="eyebrow">Visiting T or C?</span><h2>Make a day of rest.</h2><p class="lead">Plenty of clients drive in for a session and a hot springs soak. Pick your town for the drive and local tips.</p></div>
{towns()}
</div></section>

<section><div class="wrap">
<div class="head" style="text-align:center;margin-inline:auto"><span class="eyebrow">Questions</span><h2>First time? Start here.</h2></div>
{faq_list(FAQS[:6])}
<p style="text-align:center;margin-top:1.6rem"><a href="/faq/">See all questions &rarr;</a></p>
</div></section>

{cta()}
"""

ABOUT = hero("About Darlene Hanson", "Reiki Master · about eight years of practice · Truth or Consequences, New Mexico.", pill="Meet your practitioner", img="golden") + f"""
<section><div class="wrap two top">
<div>
<span class="eyebrow">Eight years of Reiki</span><h2>How Reiki found her</h2>
<p class="lead">Darlene didn't go looking for Reiki. It found her. She came across it online while researching other healing modalities, and the more she learned, the clearer it became: this was her calling.</p>
<p>Inspired by the practice, she has been sharing it with clients ever since. She first learned Reiki in person from her teacher, Brenda Valencia, and went on to complete her Level II and Reiki Master training through an established online Reiki program.</p>
<h3 style="margin-top:1.8rem">Training and credentials</h3>
<ul class="check">
<li>Reiki Master</li>
<li>First trained with Brenda Valencia</li>
<li>Level II and Master training completed</li>
<li>Insured through Beauty &amp; Bodywork Insurance</li>
<li>Independent practitioner at <a href="{SPA}" rel="noopener">Alissa &amp; Company Spa</a></li>
</ul>
<p><a class="iglink" href="{IG}" rel="noopener">{IGICON}<span>Follow Darlene on Instagram {IG_HANDLE}</span></a></p>
</div>
<div class="portrait"><picture><source srcset="/img/darlene.webp" type="image/webp"><img src="/img/darlene.jpg" width="640" height="800" alt="Darlene Hanson, Reiki Master, smiling"></picture><span class="badge">Darlene Hanson<small>Reiki Master</small></span></div>
</div></section>
{cta("Book a session with Darlene", "30 minutes · $" + PRICE + " · booked through the spa.")}
"""

SESSIONS = hero("Reiki sessions", f"One simple option: a 30-minute session for ${PRICE}, with Reiki Master Darlene Hanson.", pill="$55 · 30 minutes") + f"""
<section><div class="wrap two">
<div><span class="eyebrow">What you get</span><h2>A calm, unhurried half hour.</h2>
<p class="lead">You stay fully clothed and rest on a padded table. Darlene uses light touch, or keeps her hands just above you if you prefer.</p>
<h3 style="margin-top:1.4rem">Good to know</h3>
<ul class="check">
<li>Arrive a few minutes early for the intake form</li>
<li>Wear comfortable clothes</li>
<li>Light touch only, or hands-off if you prefer</li>
<li>Tell Darlene if anything feels uncomfortable</li>
<li>Drink water afterward</li>
<li>Plan a calm hour after, if you can</li>
</ul></div>
{PRICE_CARD}
</div></section>
<section class="sand"><div class="wrap">
<div class="head"><span class="eyebrow">The room</span><h2>A quiet place to land.</h2><p class="lead">This is where your session happens: a padded table, a blanket, pillows and soft light.</p></div>
<div class="room swipe"><figure><picture><source type="image/webp" sizes="(max-width:700px) 80vw, 560px" srcset="/img/room-table-600.webp 600w, /img/room-table.webp 900w"><img src="/img/room-table.jpg" width="900" height="900" alt="Reiki room with a padded table, blanket and pillows, a glowing salt lamp and a lotus print" loading="lazy"></picture><figcaption>A padded table, soft light and a salt lamp</figcaption></figure>
<figure><picture><source type="image/webp" sizes="(max-width:700px) 80vw, 560px" srcset="/img/room-chair-600.webp 600w, /img/room-chair.webp 900w"><img src="/img/room-chair.jpg" width="900" height="900" alt="Reiki table with green and blue pillows beside a curtained window and an upholstered chair" loading="lazy"></picture><figcaption>Pillows, a blanket and a chair</figcaption></figure></div>
</div></section>
<section class="dark"><div class="wrap">
<div class="head"><span class="eyebrow">Step by step</span><h2>What happens in a session.</h2></div>
{steps_html()}
</div></section>
<section><div class="wrap">
<div class="head"><span class="eyebrow">Gifts and rewards</span><h2>Share the calm.</h2></div>
{GIFTS}
</div></section>
<section style="padding-top:0"><div class="wrap">
<p class="note">Reiki is offered for relaxation and general well-being. It does not diagnose, treat or cure any medical condition and is not a substitute for care from a doctor or licensed professional. Keep taking any medication and following any treatment your provider has given you.</p>
</div></section>
{cta()}
"""


def faq_page():
    ld = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
        {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": re.sub(r"<[^>]+>", "", a).replace("&amp;", "&")}} for q, a in FAQS]}
    body = hero("Reiki questions", "Common questions from first-time clients, answered plainly.", pill="FAQ", img="sundog") + f"""
<section><div class="wrap">{faq_list(FAQS)}</div></section>
{cta("Still have a question?", "Call the spa and they'll help you out.")}
"""
    return body, ld


BOOK = hero("Book a Reiki session", "Sessions are booked through Alissa &amp; Company Spa. Call and ask for a Reiki session with Darlene.", pill="Monday–Sunday · times vary",
            extra=f'<div class="btns">{BOOK_BTN}<a class="btn btn-ghost" href="{MAP}" rel="noopener">Get directions</a></div>') + f"""
<section><div class="wrap two top">
<div>
<span class="eyebrow">Call to book</span><h2><a href="tel:{TEL}" style="color:inherit;text-decoration:none">{PHONE}</a></h2>
<p class="lead">Sessions are available Monday through Sunday. Times and availability vary, so call the spa to find an opening that works for you.</p>
<ol class="list-steps" style="margin-top:1.4rem">
<li><span><strong>Call the spa</strong>Ask for a Reiki session with Darlene and pick a time.</span></li>
<li><span><strong>Arrive a few minutes early</strong>You'll fill out a short intake form before every session.</span></li>
<li><span><strong>Rest</strong>Thirty quiet minutes, fully clothed. That's it.</span></li>
</ol>
<h3 style="margin-top:1.8rem">Gift certificates and rewards</h3>
<p>Gift certificates are available through the spa and good for Reiki with Darlene or any other spa service. Ask for a punch card: after your 10th visit, your next session is free. Referring a friend earns a 5% referral reward.</p>
</div>
<div>
{PRICE_CARD}
<div class="card" style="margin-top:18px"><h3>Location</h3>
<p><a href="{SPA}" rel="noopener">Alissa &amp; Company Spa</a><br>{ADDR}<br>{CITY}, {STATE} {ZIP}</p>
<p style="font-size:.95rem;color:var(--muted)">Serving Truth or Consequences, Elephant Butte, Williamsburg and Sierra County. Driving in? See the <a href="/visiting/">visitor guides</a>.</p></div>
</div>
</div></section>
"""

NOTFOUND = hero("Page not found", "That page drifted off with the sunset.", pill="404",
                extra='<div class="btns"><a class="btn btn-gold" href="/">Back to home</a></div>')


def city_page(c):
    facts = "".join(f'<li><span class="num">{i:02d}</span><h3>{t}</h3><p>{d}</p></li>' for i, (t, d) in enumerate(c["facts"], 1))
    others = " · ".join(f'<a href="/visiting/{o["slug"]}/">{o["name"]}</a>' for o in CITIES if o is not c)
    miles = c["miles"][0].upper() + c["miles"][1:]
    return hero(f"Reiki for {c['name']} visitors", c["intro"], pill=f"{miles} · {c['time']}", img="plains") + f"""
<section><div class="wrap two">
<div><span class="eyebrow">The drive</span><h2>Getting to T or C from {c["name"]}</h2>
<p class="lead"><strong>{miles}, {c["time"]}.</strong> {c["route"]}</p>
<p>Sessions are in person at Alissa &amp; Company Spa, {ADDR}, {CITY}. Call ahead to book, since times vary from day to day.</p></div>
{PRICE_CARD}
</div></section>
<section class="dark"><div class="wrap">
<div class="head"><span class="eyebrow">Hometown pride</span><h2>A few things we love about {c["name"]}</h2></div>
<ol class="steps five swipe">{facts}</ol>
</div></section>
<section><div class="wrap">
<div class="head"><span class="eyebrow">While you're here</span><h2>Make a day of it in T or C</h2></div>
{DAY}
<p class="note" style="margin-top:2rem">Also visiting from: {others} · <a href="/visiting/">All visitor guides</a></p>
</div></section>
{cta(f"Plan your visit from {c['name']}", "Call the spa to book your session before you head out.")}
"""


def visiting_hub():
    return hero("Coming from out of town?", "Plenty of Darlene's clients drive in for a Reiki session and a hot springs soak. Here's how to get here from around New Mexico.", pill="Visitor guides", img="plains") + f"""
<section><div class="wrap">
<div class="head"><span class="eyebrow">Pick your town</span><h2>Drive times to T or C</h2></div>
{towns("rows")}
</div></section>
<section class="sand"><div class="wrap two">
<div><span class="eyebrow">About the town</span><h2>About Truth or Consequences</h2>
<p class="lead">The town was called Hot Springs until 1950, when residents voted to rename it after the radio quiz show <em>Truth or Consequences</em>. Host Ralph Edwards had promised to broadcast from the first town that took the name.</p>
<p>Today T or C is known for its natural hot springs, its historic bathhouse district and its slow, friendly pace. It's a good place to rest.</p></div>
<div class="card"><h3>Where sessions happen</h3><p>Alissa &amp; Company Spa<br>{ADDR}, {CITY}, {STATE} {ZIP}</p><p>Book: <a href="tel:{TEL}">{PHONE}</a></p></div>
</div></section>
<section><div class="wrap"><div class="head"><span class="eyebrow">While you're here</span><h2>Make a day of it</h2></div>{DAY}</div></section>
{cta()}
"""


SITE_JS = """/* Header turns solid on scroll, back arrow, swipe rows + full-screen phone menu (one copy for every page). */
(function(){
  var h=document.querySelector('header.site');
  if(h){var f=function(){h.classList.toggle('solid',window.scrollY>40)};f();window.addEventListener('scroll',f,{passive:true});}
  var k=document.querySelector('.back-btn');
  if(k)k.addEventListener('click',function(e){
    if(e.metaKey||e.ctrlKey||e.shiftKey)return;
    var r=document.referrer;
    if(r&&r.indexOf(location.origin+'/')===0&&r!==location.href&&history.length>1){e.preventDefault();history.back();}
  });
  var rows=document.querySelectorAll('.swipe');
  var fit=function(){rows.forEach(function(w){if(w.scrollWidth>w.clientWidth+4)w.tabIndex=0;else w.removeAttribute('tabindex');});};
  fit();window.addEventListener('resize',fit);
  var bar=document.querySelector('header .nav');
  if(!bar||typeof HTMLDialogElement==='undefined')return;
  var links=[['Home','/'],['Sessions','/sessions/'],['About Darlene','/about/'],['FAQ','/faq/'],['Visiting T or C','/visiting/'],['Book','/book/']];
  var x='<svg viewBox="0 0 24 24" width="24" height="24" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round">';
  var b=document.createElement('button');
  b.type='button';b.className='menu-btn';b.setAttribute('aria-label','Open menu');b.setAttribute('aria-haspopup','dialog');
  b.innerHTML=x+'<path d="M4 8h16M4 16h16"/></svg>';
  bar.appendChild(b);
  var d=document.createElement('dialog');
  d.className='menu';d.setAttribute('aria-label','Menu');
  d.innerHTML='<div class="menu-top"><span class="brand">Golden Sunset Reiki</span><button type="button" class="menu-btn" aria-label="Close menu">'+x+'<path d="M6 6l12 12M18 6L6 18"/></svg></button></div><nav aria-label="Site">'+links.map(function(l){return '<a href="'+l[1]+'">'+l[0]+'</a>';}).join('')+'</nav><div class="menu-cta"><a class="btn btn-gold" href="tel:+15757403470">Call to book (575) 740-3470</a><a class="btn btn-ghost" href="https://www.instagram.com/healing_reiki_/" rel="noopener">Instagram @healing_reiki_</a></div>';
  document.body.appendChild(d);
  b.addEventListener('click',function(){d.showModal();});
  d.querySelector('.menu-btn').addEventListener('click',function(){d.close();});
  d.addEventListener('click',function(e){if(e.target.closest('a'))d.close();});
  window.matchMedia('(min-width:901px)').addEventListener('change',function(m){if(m.matches&&d.open)d.close();});
})();
"""


def make_icons():
    try:
        from PIL import Image, ImageDraw
    except ImportError:
        print("Pillow missing: app icons not rebuilt")
        return
    for size, name, pad in [(180, "apple-touch-icon.png", 0), (192, "icon-192.png", 0), (512, "icon-512.png", 0), (512, "icon-maskable-512.png", 1)]:
        s = size * 4
        im = Image.new("RGB", (s, s), "#2c1d4f")
        d = ImageDraw.Draw(im)
        for y in range(s):
            k = max(0, min(1, (y / s - .15) / .65))
            c1, c2 = (93, 67, 151), (246, 181, 74)
            d.line([(0, y), (s, y)], fill=tuple(int(c1[i] + (c2[i] - c1[i]) * k) for i in range(3)))
        sc = .72 if pad else .9
        cx, cy, r = s / 2, s * .62, s * .26 * sc
        d.ellipse([cx - r, cy - r, cx + r, cy + r], fill="#fff0bd")
        d.polygon([(0, s * .62), (s * .3, s * .56), (s * .45, s * .6), (s * .62, s * .55), (s, s * .6), (s, s), (0, s)], fill="#46336f")
        d.rectangle([0, s * .72, s, s], fill="#2c1d4f")
        im.resize((size, size), Image.LANCZOS).save(OUT / name, optimize=True)


def main():
    shutil.copytree(ROOT / "assets", OUT / "img", dirs_exist_ok=True)
    shutil.copytree(ROOT / "fonts", OUT / "fonts", dirs_exist_ok=True)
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
    (OUT / "site.js").write_text(SITE_JS)
    (OUT / "favicon.svg").write_text(LOGO.replace(' aria-hidden="true"', ' xmlns="http://www.w3.org/2000/svg"'))
    (OUT / "manifest.webmanifest").write_text(json.dumps({
        "name": NAME, "short_name": "Sunset Reiki", "start_url": "/", "display": "standalone",
        "background_color": "#2c1d4f", "theme_color": "#2c1d4f",
        "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
                  {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"},
                  {"src": "/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]}, indent=2))
    make_icons()
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
    urls = "".join(f"<url><loc>{SITE}{p}</loc></url>" for p, *_ in pages.values())
    (OUT / "sitemap.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{urls}</urlset>\n')
    (OUT / "llms.txt").write_text(f"""# {NAME}

> Reiki sessions with Reiki Master Darlene Hanson at Alissa & Company Spa, {ADDR}, {CITY}, {STATE} {ZIP}.

- Service: 30-minute Reiki session, ${PRICE}. Fully clothed, light touch.
- Practitioner: Darlene Hanson, Reiki Master, about eight years of practice, first trained with Brenda Valencia, insured through Beauty & Bodywork Insurance. Independent practitioner at Alissa & Company Spa.
- Booking: through Alissa & Company Spa, {PHONE}. Monday through Sunday, times vary.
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
    print("built", len(pages) + 1, "pages")


if __name__ == "__main__":
    main()
