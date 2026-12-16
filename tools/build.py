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
PIXEL_MS = "https://apps.microsoft.com/detail/9p7pl4x7h52p"
ITCH = "https://angel909sh.itch.io"
GITHUB = "https://github.com/Sh909"
CONTACT = "/studiario/#contact"
EXT = ' target="_blank"'  # itch.io y GitHub se abren en otra pestaña
UPDATED = "2026-12-16"
_verify = ROOT / "tools/google-site-verification.txt"
VERIFY = (f'\n<meta name="google-site-verification" content="{_verify.read_text().strip()}">'
          if _verify.exists() and _verify.read_text().strip() else "")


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


def pic(name, alt, size, cls="icon", lazy=True):
    """<picture> con AVIF (si existe) y PNG de respaldo; ancho y alto fijos para evitar saltos (CLS)."""
    lz = ' loading="lazy" decoding="async"' if lazy else ""
    if name.endswith(".svg"):
        return f'<img class="{cls}" src="/img/{name}" alt="{escape(alt)}" width="{size}" height="{size}"{lz}>'
    src = f'<source srcset="/img/{name}.avif" type="image/avif">' if (ROOT / f"img/{name}.avif").exists() else ""
    return (f'<picture>{src}<img class="{cls}" src="/img/{name}.png" alt="{escape(alt)}" '
            f'width="{size}" height="{size}"{lz}></picture>')


def chips(items):
    return "".join(f"<li>{escape(i)}</li>" for i in items)


def tags(items):
    return "".join(f"<li>#{escape(i.replace(' ', ''))}</li>" for i in items)


def head_links(lang):
    out = [f'<link rel="alternate" hreflang="{l}" href="{url(l)}">' for l in LANGS]
    out.append(f'<link rel="alternate" hreflang="x-default" href="{url("en")}">')
    return "\n".join(out)


def json_ld(lang, t, st, im):
    me = {"@id": f"{SITE}/#me"}
    apps = [
        {"@type": "MobileApplication", "name": st["name"], "alternateName": st["subtitle"],
         "description": st["promo"], "operatingSystem": "iOS 17, iPadOS 17", "applicationCategory": "EducationalApplication",
         "image": f"{SITE}/img/studiario.png", "url": f"{SITE}/studiario/", "installUrl": TESTFLIGHT,
         "keywords": ", ".join(kw(st["keywords"], 6)), "author": me},
        {"@type": "MobileApplication", "name": im["name"], "alternateName": "IMG Measures",
         "description": im["promo"], "operatingSystem": "iOS, iPadOS", "applicationCategory": "UtilitiesApplication",
         "image": f"{SITE}/img/img-medidas.png", "url": IMG_STORE, "installUrl": IMG_STORE,
         "keywords": ", ".join(kw(im["keywords"], 6)), "author": me},
        {"@type": "SoftwareApplication", "name": "PixelApp", "description": t["pixel"],
         "operatingSystem": "Windows, Linux, Android", "applicationCategory": "DesignApplication",
         "image": f"{SITE}/img/pixelapp.png", "url": PIXEL_ITCH, "downloadUrl": PIXEL_ITCH,
         "keywords": ", ".join(kw(t["pixel_kw"], 6)), "installUrl": PIXEL_MS, "sameAs": [PIXEL_MS], "author": me},
        {"@type": "SoftwareApplication", "name": "SVG Character", "description": t["svg"],
         "operatingSystem": "Windows, Linux", "applicationCategory": "DesignApplication",
         "image": f"{SITE}/img/svg-character.svg", "url": SVG_ITCH, "downloadUrl": SVG_ITCH,
         "codeRepository": SVG_GITHUB, "keywords": ", ".join(kw(t["svg_kw"], 6)), "author": me},
    ]
    graph = [
        {"@type": "WebPage", "@id": url(lang) + "#page", "url": url(lang), "name": t["title"],
         "description": t["description"], "inLanguage": lang, "isPartOf": {"@id": f"{SITE}/#site"},
         "about": me, "primaryImageOfPage": {"@type": "ImageObject", "url": f"{SITE}/img/og.jpg", "width": 1200, "height": 630},
         "dateModified": UPDATED},
        {"@type": "Person", "@id": f"{SITE}/#me", "name": "AngelF", "url": f"{SITE}/",
         "image": f"{SITE}/img/icon-370.png", "sameAs": [ITCH, GITHUB, f"{SITE}/"]},
        {"@type": "ItemList", "name": t["all_projects"],
         "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": a} for i, a in enumerate(apps)]},
    ]
    if lang == "en":
        # Nombre del sitio en Google: solo cuenta en la portada raíz.
        graph.insert(0, {"@type": "WebSite", "@id": f"{SITE}/#site", "name": "AngelF",
                         "alternateName": ["AngelF apps", "sh909.github.io"], "url": f"{SITE}/",
                         "inLanguage": LANGS, "publisher": me})
    return json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)


def page(lang):
    t = T[lang]
    st, im = store("studiario", lang), store("img", lang)
    privacy = "/studiario/privacidad.html" if lang == "es" else "/studiario/privacy.html"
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
<meta name="author" content="AngelF">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">{VERIFY}
<link rel="canonical" href="{url(lang)}">
{head_links(lang)}
<meta property="og:type" content="website">
<meta property="og:site_name" content="AngelF">
<meta property="og:title" content="{escape(t["title"])}">
<meta property="og:description" content="{escape(t["description"])}">
<meta property="og:url" content="{url(lang)}">
<meta property="og:image" content="{SITE}/img/og.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:alt" content="{escape(t["title"])}">
<meta property="og:locale" content="{LOCALE[lang]}">
{alt_locales}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{escape(t["title"])}">
<meta name="twitter:description" content="{escape(t["description"])}">
<meta name="twitter:image" content="{SITE}/img/og.jpg">
<meta name="twitter:image:alt" content="{escape(t["title"])}">
<meta name="color-scheme" content="light dark">
<meta name="theme-color" media="(prefers-color-scheme: light)" content="#e6f7f4">
<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#0e1d1b">
<meta name="application-name" content="AngelF">
<meta name="apple-mobile-web-app-title" content="AngelF">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="icon" type="image/png" sizes="192x192" href="/img/favicon-192.png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="stylesheet" href="/style.css">
<script type="application/ld+json">
{json_ld(lang, t, st, im)}
</script>
<script type="speculationrules">
{{"prefetch": [{{"where": {{"and": [{{"href_matches": "/*"}}, {{"not": {{"href_matches": "/*.pdf"}}}}, {{"not": {{"selector_matches": "[target=_blank]"}}}}]}}, "eagerness": "moderate"}}]}}
</script>
</head>
<body>
<nav class="bar" aria-label="AngelF">
  <a class="brand" href="{path(lang)}">{pic("avatar", "", 28, "mini", lazy=False)}AngelF</a>
  <button class="lang-btn" type="button" popovertarget="langs" aria-label="{escape(t["lang_label"])}: {NATIVE[lang]}">🌐 {NATIVE[lang]}</button>
  <div id="langs" class="lang-menu" popover><ul>{lang_links}</ul></div>
</nav>
<header class="hero">
  <picture class="hero-bg">
    <source type="image/avif" srcset="/img/banner-800.avif 800w, /img/banner-1600.avif 1600w, /img/banner-2048.avif 2048w" sizes="100vw">
    <img src="/img/banner-1600.jpg" srcset="/img/banner-800.jpg 800w, /img/banner-1600.jpg 1600w" sizes="100vw" alt="" width="1600" height="900" fetchpriority="high">
  </picture>
  <div class="hero-in">
    {pic("avatar", "AngelF", 128, "avatar", lazy=False)}
    <h1>AngelF</h1>
    <p class="lead">{escape(t["lead"])}</p>
    <p class="hero-links"><a href="{ITCH}"{EXT} rel="me noopener">itch.io ↗</a><a href="{GITHUB}"{EXT} rel="me noopener">GitHub ↗</a></p>
  </div>
</header>
<main>
  <section>
    <h2>{escape(t["h_apps"])}</h2>
    <div class="grid">
      <article class="card" id="studiario">
        {pic("studiario", st["name"], 96)}
        <h3>{escape(st["name"])}</h3>
        <p class="kind">{escape(st["subtitle"])}</p>
        <p class="platforms">iPhone · iPad</p>
        <p class="desc">{escape(st["promo"])}</p>
        <ul class="chips"><li class="hot">{escape(t["beta"])}</li>{chips([t["no_accounts"], t["languages_n"].format(n=15), "iOS 17+"])}</ul>
        <p class="links"><a class="btn" href="{TESTFLIGHT}">{escape(t["join_beta"])}</a></p>
        <p class="more"><a href="/studiario/">{escape(t["support"])} ›</a><a href="{privacy}">{escape(t["privacy"])} ›</a></p>
        <ul class="tags">{tags(kw(st["keywords"], 6))}</ul>
      </article>
      <article class="card" id="img-medidas">
        {pic("img-medidas", im["name"], 96)}
        <h3>{escape(im["name"])}</h3>
        <p class="kind">{escape(im["subtitle"])}</p>
        <p class="platforms">iPhone · iPad</p>
        <p class="desc">{escape(im["promo"])}</p>
        <ul class="chips">{chips([t["tools15"], t["offline"], t["languages_n"].format(n=16)])}</ul>
        <p class="links"><a class="btn" href="{IMG_STORE}">{escape(t["appstore"])}</a></p>
        <ul class="tags">{tags(kw(im["keywords"], 6))}</ul>
      </article>
    </div>
  </section>
  <section>
    <h2>{escape(t["h_tools"])}</h2>
    <div class="grid">
      <article class="card" id="pixelapp">
        {pic("pixelapp", "PixelApp", 96)}
        <h3>PixelApp</h3>
        <p class="platforms">Windows · Linux · Android</p>
        <p class="desc">{escape(t["pixel"])}</p>
        <ul class="chips">{chips([t["pwyw"], "MCP"])}</ul>
        <p class="links"><a class="btn" href="{PIXEL_MS}"{EXT} rel="noopener">{escape(t["msstore"])} ↗</a> <a class="btn alt" href="{PIXEL_ITCH}"{EXT} rel="noopener">{escape(t["itch"])} ↗</a></p>
        <ul class="tags">{tags(kw(t["pixel_kw"], 6))}</ul>
      </article>
      <article class="card" id="svg-character">
        {pic("svg-character.svg", "SVG Character", 96)}
        <h3>SVG Character</h3>
        <p class="platforms">Windows · Linux</p>
        <p class="desc">{escape(t["svg"])}</p>
        <ul class="chips">{chips([t["open_source"], t["languages_n"].format(n=16)])}</ul>
        <p class="links"><a class="btn" href="{SVG_ITCH}"{EXT} rel="noopener">{escape(t["itch"])} ↗</a></p>
        <p class="more"><a href="{SVG_GITHUB}"{EXT} rel="noopener">{escape(t["github"])} ↗</a></p>
        <ul class="tags">{tags(kw(t["svg_kw"], 6))}</ul>
      </article>
    </div>
  </section>
</main>
<footer>
  <p class="social"><a href="{ITCH}"{EXT} rel="me noopener">itch.io ↗</a><a href="{GITHUB}"{EXT} rel="me noopener">GitHub ↗</a><a href="{CONTACT}">{escape(t["contact"])}</a></p>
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
