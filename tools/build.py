"""Genera la portada en cada idioma (/ en inglés y /<código>/ en los demás), sitemap.xml y robots.txt.
Uso: python3 tools/build.py   (después de cambiar tools/content.py o tools/apps.json).
El enlace «Contacto» lleva a la sección de contacto de la página de soporte de Studiario."""
import json
from html import escape
from pathlib import Path
from content import LANGS, NATIVE, LOCALE, STUDIARIO_RU, T

SITE = "https://sh909.github.io"
ROOT = Path(__file__).resolve().parent.parent
APPS = json.loads((ROOT / "tools/apps.json").read_text())
TESTFLIGHT = "https://testflight.apple.com/join/ndDvgDE2"
IMG_STORE = "https://apps.apple.com/app/id6837045210"
PIXEL_ITCH = "https://angel909sh.itch.io/pixelapp"
SVG_ITCH = "https://angel909sh.itch.io/svg-character"
SVG_GITHUB = "https://github.com/Sh909/SVG-Character"
ITCH = "https://angel909sh.itch.io"
GITHUB = "https://github.com/Sh909"
CONTACT = "/studiario/#contact"
UPDATED = "2026-12-16"


def url(lang):
    return f"{SITE}/" if lang == "en" else f"{SITE}/{lang}/"


def path(lang):
    return "/" if lang == "en" else f"/{lang}/"


def store(app, lang):
    if app == "studiario" and lang == "ru":
        return STUDIARIO_RU
    return APPS[app].get(lang) or APPS[app]["en"]


def kw(s, n):
    return [k.strip() for k in s.split(",") if k.strip()][:n]


def chips(items):
    return "".join(f"<li>{escape(i)}</li>" for i in items)


def tags(items):
    return "".join(f"<li>#{escape(i.replace(' ', ''))}</li>" for i in items)


def head_links(lang):
    out = [f'<link rel="alternate" hreflang="{l}" href="{url(l)}">' for l in LANGS]
    out.append(f'<link rel="alternate" hreflang="x-default" href="{url("en")}">')
    return "\n".join(out)


def json_ld(lang, t, st, im):
    privacy = "/studiario/privacidad.html" if lang == "es" else "/studiario/privacy.html"
    me = {"@id": f"{SITE}/#me"}
    apps = [
        {"@type": "MobileApplication", "name": st["name"], "alternateName": st["subtitle"],
         "description": st["promo"], "operatingSystem": "iOS 17, iPadOS 17", "applicationCategory": "EducationalApplication",
         "image": f"{SITE}/img/studiario.png", "url": f"{SITE}/studiario/", "installUrl": TESTFLIGHT,
         "keywords": st["keywords"], "author": me, "privacyPolicy": SITE + privacy},
        {"@type": "MobileApplication", "name": im["name"], "alternateName": "IMG Measures",
         "description": im["promo"], "operatingSystem": "iOS, iPadOS", "applicationCategory": "UtilitiesApplication",
         "image": f"{SITE}/img/img-medidas.png", "url": IMG_STORE, "installUrl": IMG_STORE,
         "keywords": im["keywords"], "author": me},
        {"@type": "SoftwareApplication", "name": "PixelApp", "description": t["pixel"],
         "operatingSystem": "Windows, Linux, Android", "applicationCategory": "DesignApplication",
         "image": f"{SITE}/img/pixelapp.png", "url": PIXEL_ITCH, "downloadUrl": PIXEL_ITCH,
         "keywords": t["pixel_kw"], "author": me},
        {"@type": "SoftwareApplication", "name": "SVG Character", "description": t["svg"],
         "operatingSystem": "Windows, Linux", "applicationCategory": "DesignApplication",
         "image": f"{SITE}/img/svg-character.svg", "url": SVG_ITCH, "downloadUrl": SVG_ITCH,
         "codeRepository": SVG_GITHUB, "keywords": t["svg_kw"], "author": me},
    ]
    graph = [
        {"@type": "WebSite", "@id": f"{SITE}/#site", "name": "AngelF", "url": f"{SITE}/",
         "inLanguage": LANGS, "publisher": me},
        {"@type": "WebPage", "@id": url(lang) + "#page", "url": url(lang), "name": t["title"],
         "description": t["description"], "inLanguage": lang, "isPartOf": {"@id": f"{SITE}/#site"},
         "about": me, "primaryImageOfPage": f"{SITE}/img/og.jpg", "dateModified": UPDATED},
        {"@type": "Person", "@id": f"{SITE}/#me", "name": "AngelF", "url": f"{SITE}/",
         "image": f"{SITE}/img/avatar.png", "sameAs": [ITCH, GITHUB]},
        {"@type": "ItemList", "name": t["all_projects"],
         "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": a} for i, a in enumerate(apps)]},
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)


def page(lang):
    t = T[lang]
    st, im = store("studiario", lang), store("img", lang)
    privacy = "/studiario/privacidad.html" if lang == "es" else "/studiario/privacy.html"
    keywords = ",".join(kw(st["keywords"], 6) + kw(im["keywords"], 6) + kw(t["pixel_kw"], 4) + kw(t["svg_kw"], 4))
    alt_locales = "\n".join(f'<meta property="og:locale:alternate" content="{LOCALE[l]}">' for l in LANGS if l != lang)
    lang_links = "".join(
        f'<li><a href="{path(l)}" hreflang="{l}" lang="{l}"' + (' aria-current="page"' if l == lang else "")
        + f">{NATIVE[l]}</a></li>" for l in LANGS)
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(t["title"])}</title>
<meta name="description" content="{escape(t["description"])}">
<meta name="keywords" content="{escape(keywords)}">
<meta name="author" content="AngelF">
<meta name="robots" content="index,follow,max-image-preview:large">
<link rel="canonical" href="{url(lang)}">
{head_links(lang)}
<meta property="og:type" content="website">
<meta property="og:site_name" content="AngelF">
<meta property="og:title" content="{escape(t["title"])}">
<meta property="og:description" content="{escape(t["description"])}">
<meta property="og:url" content="{url(lang)}">
<meta property="og:image" content="{SITE}/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="675">
<meta property="og:image:alt" content="AngelF">
<meta property="og:locale" content="{LOCALE[lang]}">
{alt_locales}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{escape(t["title"])}">
<meta name="twitter:description" content="{escape(t["description"])}">
<meta name="twitter:image" content="{SITE}/img/og.jpg">
<meta name="theme-color" content="#21bfae">
<link rel="icon" type="image/png" href="/img/favicon.png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="stylesheet" href="/style.css">
<script type="application/ld+json">
{json_ld(lang, t, st, im)}
</script>
</head>
<body>
<header class="hero">
  <div class="banner"><img src="/img/banner.jpg" alt="" width="1600" height="900" fetchpriority="high"></div>
  <div class="intro">
    <img class="avatar" src="/img/avatar.png" alt="AngelF" width="160" height="160">
    <div class="who">
      <h1>AngelF</h1>
      <p class="lead">{escape(t["lead"])}</p>
    </div>
    <details class="lang">
      <summary aria-label="{escape(t["lang_label"])}">🌐 {NATIVE[lang]}</summary>
      <ul>{lang_links}</ul>
    </details>
  </div>
</header>
<main>
  <section>
    <h2>{escape(t["h_apps"])}</h2>
    <div class="grid">
      <article class="card" id="studiario">
        <div class="top"><img src="/img/studiario.png" alt="{escape(st["name"])}" width="72" height="72" loading="lazy">
          <div><h3>{escape(st["name"])}</h3><p class="kind">{escape(st["subtitle"])} · iPhone · iPad</p></div></div>
        <p>{escape(st["promo"])}</p>
        <ul class="chips"><li class="hot">{escape(t["beta"])}</li>{chips([t["no_accounts"], t["languages_n"].format(n=15), "iOS 17+"])}</ul>
        <ul class="tags">{tags(kw(st["keywords"], 6))}</ul>
        <p class="links"><a class="btn" href="{TESTFLIGHT}">{escape(t["join_beta"])}</a>
          <a href="/studiario/">{escape(t["support"])}</a> <a href="{privacy}">{escape(t["privacy"])}</a></p>
      </article>
      <article class="card" id="img-medidas">
        <div class="top"><img src="/img/img-medidas.png" alt="{escape(im["name"])}" width="72" height="72" loading="lazy">
          <div><h3>{escape(im["name"])}</h3><p class="kind">{escape(im["subtitle"])} · iPhone · iPad</p></div></div>
        <p>{escape(im["promo"])}</p>
        <ul class="chips">{chips([t["tools15"], t["offline"], t["languages_n"].format(n=16)])}</ul>
        <ul class="tags">{tags(kw(im["keywords"], 6))}</ul>
        <p class="links"><a class="btn" href="{IMG_STORE}">{escape(t["appstore"])}</a></p>
      </article>
    </div>
  </section>
  <section>
    <h2>{escape(t["h_tools"])}</h2>
    <div class="grid">
      <article class="card" id="pixelapp">
        <div class="top"><img src="/img/pixelapp.png" alt="PixelApp" width="72" height="72" loading="lazy">
          <div><h3>PixelApp</h3><p class="kind">Windows · Linux · Android</p></div></div>
        <p>{escape(t["pixel"])}</p>
        <ul class="chips">{chips([t["pwyw"], "MCP"])}</ul>
        <ul class="tags">{tags(kw(t["pixel_kw"], 6))}</ul>
        <p class="links"><a class="btn" href="{PIXEL_ITCH}">{escape(t["itch"])}</a></p>
      </article>
      <article class="card" id="svg-character">
        <div class="top"><img src="/img/svg-character.svg" alt="SVG Character" width="72" height="72" loading="lazy">
          <div><h3>SVG Character</h3><p class="kind">Windows · Linux</p></div></div>
        <p>{escape(t["svg"])}</p>
        <ul class="chips">{chips([t["open_source"], t["languages_n"].format(n=16)])}</ul>
        <ul class="tags">{tags(kw(t["svg_kw"], 6))}</ul>
        <p class="links"><a class="btn" href="{SVG_ITCH}">{escape(t["itch"])}</a> <a href="{SVG_GITHUB}">{escape(t["github"])}</a></p>
      </article>
    </div>
  </section>
</main>
<footer>
  <p class="social"><a href="{ITCH}" rel="me">itch.io</a> <a href="{GITHUB}" rel="me">GitHub</a> <a href="{CONTACT}">{escape(t["contact"])}</a></p>
  <nav aria-label="{escape(t["lang_label"])}"><ul class="langs">{lang_links}</ul></nav>
  <p class="small">{escape(t["footer"])}</p>
</footer>
</body>
</html>
"""


def sitemap():
    alts = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{url(l)}"/>' for l in LANGS)
    alts += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{url("en")}"/>'
    entries = [f"  <url>\n    <loc>{url(l)}</loc>\n    <lastmod>{UPDATED}</lastmod>{alts}\n  </url>" for l in LANGS]
    st_alt = (f'\n    <xhtml:link rel="alternate" hreflang="en" href="{SITE}/studiario/privacy.html"/>'
              f'\n    <xhtml:link rel="alternate" hreflang="es" href="{SITE}/studiario/privacidad.html"/>')
    entries.append(f"  <url>\n    <loc>{SITE}/studiario/</loc>\n    <lastmod>{UPDATED}</lastmod>\n  </url>")
    for p in ("privacy.html", "privacidad.html"):
        entries.append(f"  <url>\n    <loc>{SITE}/studiario/{p}</loc>\n    <lastmod>{UPDATED}</lastmod>{st_alt}\n  </url>")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + "\n".join(entries) + "\n</urlset>\n")


for lang in LANGS:
    out = ROOT / ("index.html" if lang == "en" else f"{lang}/index.html")
    out.parent.mkdir(exist_ok=True)
    out.write_text(page(lang))
(ROOT / "sitemap.xml").write_text(sitemap())
(ROOT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
print(f"{len(LANGS)} páginas, sitemap.xml y robots.txt")
