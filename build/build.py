"""Builds index.html from copy.json. Counts and links live in copy.json; icon names come from each pack's manifest.

    python3 build/build.py
"""
import json
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
c = json.loads((ROOT / "build/copy.json").read_text())
icons = json.loads((ROOT / "build/icons.json").read_text())
e = escape


def paras(text):
    return "".join(f"<p>{e(p)}</p>" for p in text.split("\n\n"))


def grid(prefix, items, cls):
    cells = "".join(
        f'<li><img src="img/icons/{prefix}-{i}.webp" width="64" height="64" alt="{e(name)}" loading="lazy"></li>'
        for i, name in items)
    return f'<ul class="icons {cls}">{cells}</ul>'


def edition(d):
    where = f'<a href="{d["url"]}">{e(d["store"])}</a>' if d.get("url") else f'{e(d["store"])}, coming soon'
    return f"<li><strong>{e(d['engine'])}:</strong> {where}</li>"


def kit(k):
    editions = "".join(edition(d) for d in k["editions"])
    return f"""<article class="kit" id="{k['id']}">
<picture><img src="img/{k['img']}-800.webp" srcset="img/{k['img']}-800.webp 800w, img/{k['img']}-1600.webp 1600w"
 sizes="(min-width: 960px) 560px, 100vw" width="{k['w']}" height="{k['h']}" alt="{e(k['alt'])}" loading="lazy"></picture>
<div class="kit-text"><h3>{e(k['name'])}</h3>{paras(k['text'])}
<p class="buy"><a class="button" href="{k['url']}">Get it for Godot 4 on itch.io</a></p>
<ul class="editions small">{editions}</ul></div></article>"""


def icon_pack(p):
    return f"""<article class="pack" id="{p['id']}">
<div class="pack-text"><h3>{e(p['name'])}</h3>{paras(p['text'])}
<p class="buy"><a class="button" href="{p['url']}">{e(p['name'])} on itch.io</a></p></div>
{grid(p['prefix'], icons[p['prefix']], p['id'])}</article>"""


samples = "".join(f'<li><a href="{s["url"]}">{e(s["name"])}</a> <span class="small">{e(s["what"])}</span></li>'
                  for s in c["samples"])

html = f"""<!DOCTYPE html>
<html lang="en-GB">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(c['site_title'])}</title>
<meta name="description" content="{e(c['meta_description'])}">
<link rel="canonical" href="https://rocostudios.co.uk/">
<link rel="icon" href="favicon.ico" sizes="16x16 32x32 48x48">
<link rel="icon" href="img/mark.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="img/avatar-180.png">
<meta property="og:type" content="website">
<meta property="og:title" content="Roco Studios">
<meta property="og:description" content="{e(c['meta_description'])}">
<meta property="og:url" content="https://rocostudios.co.uk/">
<meta property="og:image" content="https://rocostudios.co.uk/img/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preload" href="fonts/lato-black.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="site.css">
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="top"><div class="wrap">
<a class="brand" href="./"><img src="img/mark.svg" width="48" height="40" alt=""><span class="word">ROCO <b>STUDIOS</b></span></a>
<nav aria-label="Main"><a href="#kits">Prop kits</a><a href="#icons">Icons</a><a href="#samples">Free samples</a><a href="#contact">Contact</a></nav>
</div></header>
<main id="main">
<section class="hero"><div class="wrap">
<h1>{e(c['tagline'])}</h1>
{paras(c['hero_intro'])}
</div></section>
<section id="kits"><div class="wrap">
<h2>{e(c['kits_heading'])}</h2>
<p class="intro">{e(c['kits_intro'])}</p>
{''.join(kit(k) for k in c['kits'])}
</div></section>
<section id="icons"><div class="wrap">
<h2>{e(c['icons_heading'])}</h2>
<p class="intro">{e(c['icons_intro'])}</p>
{''.join(icon_pack(p) for p in c['icon_packs'])}
</div></section>
<section id="samples"><div class="wrap">
<h2>{e(c['samples_heading'])}</h2>
<p class="intro">{e(c['samples_intro'])}</p>
<ul class="samples">{samples}</ul>
</div></section>
<section id="contact"><div class="wrap">
<h2>{e(c['contact_heading'])}</h2>
<p>{e(c['how_we_work'])}</p>
<p>{e(c['contact_text'])}</p>
<p class="email"><a href="mailto:{c['email']}">{c['email']}</a></p>
</div></section>
</main>
<footer><div class="wrap">
<p>{e(c['privacy_line'])}</p>
<p>Roco Studios, United Kingdom. <a href="https://roco-studios.itch.io">All our packs on itch.io</a></p>
</div></footer>
</body>
</html>
"""
(ROOT / "index.html").write_text(html)
print("index.html", len(html), "bytes")
