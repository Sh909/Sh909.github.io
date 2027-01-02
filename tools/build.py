"""Genera la web: portada y página propia de cada app en 16 idiomas, sitemap.xml y robots.txt.
  /                 portada en inglés          /<código>/              portada en otro idioma
  /<app>/           página de la app (inglés)  /<código>/<app>/        página de la app en otro idioma
Uso: python3 tools/build.py   (después de cambiar tools/content.py, tools/app_texts.py o tools/apps.json).
La página inglesa de Studiario (/studiario/) es también la web de soporte: su parte de preguntas,
contacto, privacidad y guía sale de tools/studiario-support.en.html, que se edita a mano.
La política de privacidad de IMG Medidas (/img-medidas/privacy.html y /<código>/img-medidas/privacy.html)
sale de tools/img-privacy/<código>.txt: ahí se cambian el texto y su fecha.
La de PDF Simple (/pdf-simple/privacy.html y /<código>/pdf-simple/privacy.html, en sus 17 idiomas) sale igual
de tools/pdf-privacy/<código>.txt. Cuando Apple apruebe la app y se publique, cambia PDF_PUBLISHED a True: sus
páginas enlazan entonces la App Store y hablan también de iPhone y iPad.
Descargas para Mac (PDF Simple y Studiario): MAC_FILES tiene la dirección de cada archivo y tools/mac_app.py, los
textos. Al sacar una versión, sube el archivo a GitHub (Releases) y cambia aquí su dirección."""
import hashlib
import json
import re
from html import escape
from pathlib import Path
from content import LANGS, NATIVE, LOCALE, STUDIARIO_RU, T
from faq import FAQ
from img_support import IMG_SUPPORT
from seo import SEO
from mac_app import MAC, PDF, PDF_FAQ, PDF_SEO
from app_texts import UI, PIXEL, SVG, PV, STUDIARIO_RU_DESC

SITE = "https://sh909.github.io"
ROOT = Path(__file__).resolve().parent.parent
APPS = json.loads((ROOT / "tools/apps.json").read_text())
SUPPORT_EN = (ROOT / "tools/studiario-support.en.html").read_text()
TESTFLIGHT = "https://testflight.apple.com/join/ndDvgDE2"
IMG_STORE = "https://apps.apple.com/app/id6837045210"
PDF_STORE = "https://apps.apple.com/app/id6854306430"
PDF_PUBLISHED = False  # True cuando la app esté en la App Store
PDF_GITHUB = "https://github.com/Sh909/pdf-simple"
MAC_FILES = {
    "pdf": PDF_GITHUB + "/releases/download/v1.13.6/PDF-Simple-1.13.6.zip",
    "studiario": "https://github.com/Sh909/Sh909.github.io/releases/download/studiario-mac-1.2/Studiario-Mac-1.2.zip",
}
PIXEL_ITCH = "https://angel909sh.itch.io/pixelapp"
SVG_ITCH = "https://angel909sh.itch.io/svg-character"
SVG_GITHUB = "https://github.com/Sh909/SVG-Character"
PV_GITHUB = "https://github.com/Sh909/PhoneVision"
PIXEL_MS = "https://apps.microsoft.com/detail/9p7pl4x7h52p"
ITCH = "https://angel909sh.itch.io"
GITHUB = "https://github.com/Sh909"
CONTACT = "/studiario/#contact"
EMAIL = "angelfernandez94.af@gmail.com"
EXT = ' target="_blank"'  # itch.io, GitHub y tiendas de Windows se abren en otra pestaña
UPDATED = "2026-12-30"
PRIVACY_UPDATED = "2026-12-20"  # las páginas de privacidad: las escribe make_privacy.py, en el proyecto de Studiario
IMG_PRIVACY_UPDATED = "2026-12-23"  # sitemap; la fecha visible está en tools/img-privacy/*.txt
PDF_PRIVACY_UPDATED = "2026-12-29"  # sitemap; la fecha visible está en tools/pdf-privacy/*.txt
ORDER = ["studiario", "pdf", "img", "phonevision", "pixel", "svg"]
SLUG = {"studiario": "studiario", "pdf": "pdf-simple", "img": "img-medidas", "phonevision": "phonevision", "pixel": "pixelapp", "svg": "svg-character"}
for _l in LANGS:
    FAQ[_l]["pdf"] = PDF_FAQ[_l]
    SEO[_l]["pdf"], SEO[_l]["pdf_desc"] = PDF_SEO[_l]
_verify = ROOT / "tools/google-site-verification.txt"
VERIFY = (f'\n<meta name="google-site-verification" content="{_verify.read_text().strip()}">'
          if _verify.exists() and _verify.read_text().strip() else "")
# Detección de idioma: solo actúa en las páginas en inglés (x-default) y sin «#sección». Respeta el idioma que
# el visitante elija en el menú. Los demás idiomas no redirigen nunca, para que enlaces y buscadores lleguen a cada uno.
# Versión en la dirección: al cambiar el archivo, el navegador no mezcla la página nueva con estilos viejos de su caché.
def versioned(name):
    return f"/{name}?v={hashlib.sha256((ROOT / name).read_bytes()).hexdigest()[:8]}"
LANG_JS = (ROOT / "tools/lang.js").read_text().strip()
SPECULATION = ('{"prefetch": [{"where": {"and": [{"href_matches": "/*"}, {"not": {"href_matches": "/*.pdf"}}, '
               '{"not": {"selector_matches": "[target=_blank]"}}]}, "eagerness": "moderate"}]}')


# ---------- direcciones

def path(lang, app=None):
    base = "/" if lang == "en" else f"/{lang}/"
    return base + (f"{SLUG[app]}/" if app else "")


def url(lang, app=None):
    return SITE + path(lang, app)


def privacy_page(lang):
    """Política de privacidad de Studiario: en los 15 idiomas de la app (en ruso, la inglesa)."""
    return {"en": "studiario/privacy.html", "ru": "studiario/privacy.html",
            "es": "studiario/privacidad.html"}.get(lang, f"{lang}/studiario/privacy.html")


def out_file(lang, app=None):
    return ROOT / path(lang, app).lstrip("/") / "index.html"


# ---------- datos de cada app

def store(app, lang):
    if app == "studiario" and lang == "ru":
        return dict(STUDIARIO_RU, description=STUDIARIO_RU_DESC)
    return APPS[app].get(lang) or APPS[app]["en"]


def kw(s, n):
    return [k.strip() for k in s.split(",") if k.strip()][:n]


def info(app, lang):
    """Todo lo que la portada y la página propia muestran de una app."""
    t, u = T[lang], UI[lang]
    if app == "studiario":
        s = store(app, lang)
        privacy = "/" + privacy_page(lang)
        return dict(
            name=s["name"], subtitle=s["subtitle"], promo=s["promo"], keywords=kw(s["keywords"], 12),
            desc=s["description"], icon="studiario", platforms="iPhone · iPad · Mac", type="MobileApplication",
            os="iOS 17, iPadOS 17, macOS 14", category="EducationalApplication",
            chips=[t["no_accounts"], t["languages_n"].format(n=15), "iOS 17+ · macOS 14+"], hot=t["beta"],
            buttons=[(t["join_beta"], TESTFLIGHT, False, "btn"), (MAC[lang][0], MAC_FILES[app], False, "btn alt")],
            more=[(t["support"], "#support" if lang == "en" else "/studiario/#support"), (t["privacy"], privacy)],
            ld={"installUrl": TESTFLIGHT, "downloadUrl": MAC_FILES[app]})
    if app == "pdf":
        s = PDF[lang]
        desc = (ROOT / f"tools/pdf-description/{lang}.txt").read_text()
        if not PDF_PUBLISHED:  # el primer párrafo habla de iPhone y iPad, que aún no se pueden descargar
            desc = desc.split("\n\n", 1)[1]
        store_button = [(t["appstore"], PDF_STORE, False, "btn")] if PDF_PUBLISHED else []
        return dict(
            name=s["name"], subtitle=s["subtitle"], promo=s["promo"], keywords=kw(s["keywords"], 12),
            desc=desc, icon="pdf-simple", platforms="iPhone · iPad · Mac" if PDF_PUBLISHED else "Mac",
            type="SoftwareApplication", os="iOS 17, iPadOS 17, macOS 14" if PDF_PUBLISHED else "macOS 14",
            category="BusinessApplication", chips=[t["free"], t["open_source"], t["offline"], t["languages_n"].format(n=17)], hot=None,
            buttons=store_button + [(MAC[lang][0], MAC_FILES[app], False, "btn alt" if PDF_PUBLISHED else "btn"),
                                    (t["github"] + " ↗", PDF_GITHUB, True, "btn alt")],
            more=[(t["privacy"], pdf_page(lang if lang in PDF_LANGS else "en"))],
            ld={"downloadUrl": MAC_FILES[app], "codeRepository": PDF_GITHUB, "sameAs": [PDF_GITHUB]})
    if app == "img":
        s = store(app, lang)
        return dict(
            name=s["name"], subtitle=s["subtitle"], promo=s["promo"], keywords=kw(s["keywords"], 12),
            desc=s["description"], icon="img-medidas", platforms="iPhone · iPad", type="MobileApplication",
            os="iOS 27.2, iPadOS 27.2", category="UtilitiesApplication",
            chips=[t["tools15"], t["offline"], t["languages_n"].format(n=16)], hot=None,
            buttons=[(t["appstore"], IMG_STORE, False, "btn")], more=[(t["privacy"], path(lang, "img") + "privacy.html")],
            ld={"alternateName": [s["subtitle"], "IMG Measures"], "installUrl": IMG_STORE, "sameAs": [IMG_STORE]})
    if app == "phonevision":
        return dict(
            name="PhoneVision", subtitle=u["pv_sub"], promo=t["pv"], keywords=kw(t["pv_kw"], 12),
            desc=PV[lang], icon="phonevision", platforms="iPhone · Mac", type="SoftwareApplication",
            os="iOS 27, macOS 27", category="MultimediaApplication",
            chips=[t["open_source"], t["languages_n"].format(n=15), "iOS 27 · macOS 27"], hot=None,
            buttons=[(t["github"] + " ↗", PV_GITHUB, True, "btn")],
            more=[], ld={"codeRepository": PV_GITHUB, "sameAs": [PV_GITHUB]})
    if app == "pixel":
        return dict(
            name="PixelApp", subtitle=u["pixel_sub"], promo=t["pixel"], keywords=kw(t["pixel_kw"], 12),
            desc=PIXEL[lang], icon="pixelapp", platforms="Windows · Linux · Android", type="SoftwareApplication",
            os="Windows, Linux, Android", category="DesignApplication",
            chips=[t["pwyw"], "MCP", t["languages_n"].format(n=15)], hot=None,
            buttons=[(t["msstore"] + " ↗", PIXEL_MS, True, "btn"), (t["itch"] + " ↗", PIXEL_ITCH, True, "btn alt")],
            more=[], ld={"downloadUrl": PIXEL_ITCH, "installUrl": PIXEL_MS, "sameAs": [PIXEL_MS, PIXEL_ITCH]})
    return dict(
        name="SVG Character", subtitle=u["svg_sub"], promo=t["svg"], keywords=kw(t["svg_kw"], 12),
        desc=SVG[lang], icon="svg-character", platforms="Windows · Linux", type="SoftwareApplication",
        os="Windows, Linux", category="DesignApplication",
        chips=[t["open_source"], t["languages_n"].format(n=16)], hot=None,
        buttons=[(t["itch"] + " ↗", SVG_ITCH, True, "btn"), (t["github"] + " ↗", SVG_GITHUB, True, "btn alt")],
        more=[], ld={"downloadUrl": SVG_ITCH, "codeRepository": SVG_GITHUB, "sameAs": [SVG_ITCH, SVG_GITHUB]})


# ---------- piezas de HTML

def pic(name, alt, size, cls="icon", lazy=True):
    """<picture> con AVIF (si existe) y PNG de respaldo; ancho y alto fijos para evitar saltos (CLS)."""
    lz = ' loading="lazy" decoding="async"' if lazy else ""
    src = f'<source srcset="/img/{name}.avif" type="image/avif">' if (ROOT / f"img/{name}.avif").exists() else ""
    return (f'<picture>{src}<img class="{cls}" src="/img/{name}.png" alt="{escape(alt)}" '
            f'width="{size}" height="{size}"{lz}></picture>')


def chips(items, hot=None):
    first = f'<li class="hot">{escape(hot)}</li>' if hot else ""
    return first + "".join(f"<li>{escape(i)}</li>" for i in items)


def tags(items):
    return "".join(f"<li>{escape(i)}</li>" for i in items)


def buttons(a):
    return " ".join(f'<a class="{cls}" href="{href}"' + (f'{EXT} rel="noopener"' if ext else "") + f">{escape(label)}</a>"
                    for label, href, ext, cls in a["buttons"])


def more_links(a):
    return "".join(f'<a href="{href}">{escape(label)} ›</a>' for label, href in a["more"])


def bullet(line):
    """«• Etiqueta: texto» → etiqueta en negrita si es corta (herramientas de IMG Medidas, temas…)."""
    text = line[2:].strip()
    m = re.match(r"^([^:：]{1,22})[:：]\s*(.+)$", text)
    if m:
        return f"<li><strong>{escape(m.group(1))}:</strong> {escape(m.group(2))}</li>"
    return f"<li>{escape(text)}</li>"


def describe(text):
    """Descripción de la ficha → introducción, tarjetas de funciones (título + lista) y notas finales."""
    blocks = [b.strip() for b in text.strip().split("\n\n") if b.strip()]
    intro, feats, notes = blocks[0], [], []
    for b in blocks[1:]:
        lines = b.splitlines()
        if len(lines) > 1 and not lines[0].startswith("•") and all(l.startswith("•") for l in lines[1:]):
            feats.append(f'<section class="feat"><h2>{escape(lines[0])}</h2><ul>{"".join(bullet(l) for l in lines[1:])}</ul></section>')
        elif len(lines) == 2 and not lines[1].startswith("•"):
            feats.append(f'<section class="feat"><h2>{escape(lines[0])}</h2><p>{escape(lines[1])}</p></section>')
        else:
            notes.append(f"<p>{escape(' '.join(lines))}</p>")
    features = [re.sub(r"^•\s*", "", l) for b in blocks[1:] for l in b.splitlines() if l.startswith("•")]
    html = (f'<p class="intro">{escape(intro)}</p>\n<div class="feats">{"".join(feats)}</div>\n'
            + (f'<div class="notes">{"".join(notes)}</div>' if notes else ""))
    return html, intro, features


def lang_links(lang, app=None):
    return "".join(f'<li><a href="{path(l, app)}" hreflang="{l}" lang="{l}"' + (' aria-current="page"' if l == lang else "")
                   + f">{NATIVE[l]}</a></li>" for l in LANGS)


def head(lang, app, title, desc, image, image_w, image_h, image_type, image_alt, card, ld, extra=""):
    alternates = "\n".join(f'<link rel="alternate" hreflang="{l}" href="{url(l, app)}">' for l in LANGS)
    alternates += f'\n<link rel="alternate" hreflang="x-default" href="{url("en", app)}">'
    alt_locales = "\n".join(f'<meta property="og:locale:alternate" content="{LOCALE[l]}">' for l in LANGS if l != lang)
    return f"""<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title>
<meta name="description" content="{escape(desc)}">
<meta name="author" content="AngelF">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">{VERIFY}
<link rel="canonical" href="{url(lang, app)}">
{alternates}
<script>{LANG_JS}</script>
<meta property="og:type" content="website">
<meta property="og:site_name" content="AngelF">
<meta property="og:title" content="{escape(title)}">
<meta property="og:description" content="{escape(desc)}">
<meta property="og:url" content="{url(lang, app)}">
<meta property="og:image" content="{SITE}/img/{image}">
<meta property="og:image:width" content="{image_w}">
<meta property="og:image:height" content="{image_h}">
<meta property="og:image:type" content="{image_type}">
<meta property="og:image:alt" content="{escape(image_alt)}">
<meta property="og:locale" content="{LOCALE[lang]}">
{alt_locales}
<meta name="twitter:card" content="{card}">
<meta name="twitter:title" content="{escape(title)}">
<meta name="twitter:description" content="{escape(desc)}">
<meta name="twitter:image" content="{SITE}/img/{image}">
<meta name="twitter:image:alt" content="{escape(image_alt)}">
{extra}<meta name="color-scheme" content="light dark">
<meta name="theme-color" media="(prefers-color-scheme: light)" content="#e6f7f4">
<meta name="theme-color" media="(prefers-color-scheme: dark)" content="#0e1d1b">
<meta name="application-name" content="AngelF">
<meta name="apple-mobile-web-app-title" content="AngelF">
<link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48">
<link rel="icon" type="image/png" sizes="192x192" href="/img/favicon-192.png">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
<link rel="stylesheet" href="{versioned("style.css")}">
<script type="application/ld+json">
{json.dumps({"@context": "https://schema.org", "@graph": ld}, ensure_ascii=False, indent=1)}
</script>
<script type="speculationrules">
{SPECULATION}
</script>
</head>
<body>
<nav class="bar" aria-label="AngelF">
  <a class="brand" href="{path(lang)}">{pic("avatar", "", 28, "mini", lazy=False)}AngelF</a>
  <button class="lang-btn" type="button" popovertarget="langs" aria-label="{escape(T[lang]["lang_label"])}: {NATIVE[lang]}">🌐 {NATIVE[lang]}</button>
  <div id="langs" class="lang-menu" popover><ul>{lang_links(lang, app)}</ul></div>
</nav>
"""


def footer(lang, app=None):
    t = T[lang]
    return f"""<footer>
  <p class="social"><a href="{ITCH}"{EXT} rel="me noopener">itch.io ↗</a><a href="{GITHUB}"{EXT} rel="me noopener">GitHub ↗</a><a href="{"#contact" if app == "img" else CONTACT}">{escape(t["contact"])}</a></p>
  <nav aria-label="{escape(t["lang_label"])}"><ul class="langs">{lang_links(lang, app)}</ul></nav>
  <p class="small">{escape(t["footer"])}</p>
</footer>
</body>
</html>
"""


# ---------- datos estructurados

ME = {"@id": f"{SITE}/#me"}


def app_ld(app, lang, a, features=None):
    d = {"@type": a["type"], "@id": url(lang, app) + "#app", "name": a["name"], "description": a["promo"],
         "operatingSystem": a["os"], "applicationCategory": a["category"], "image": f"{SITE}/img/{a['icon']}.png",
         "url": url(lang, app), "keywords": ", ".join(a["keywords"][:6]), "inLanguage": lang, "author": ME}
    if app not in ("img",):
        d["alternateName"] = a["subtitle"]
    d.update(a["ld"])
    if features:
        d["featureList"] = features
    return d


def site_node():
    return {"@type": "WebSite", "@id": f"{SITE}/#site", "name": "AngelF", "alternateName": ["AngelF apps", "sh909.github.io"],
            "url": f"{SITE}/", "inLanguage": LANGS, "publisher": ME}


def person_node():
    return {"@type": "Person", "@id": f"{SITE}/#me", "name": "AngelF", "url": f"{SITE}/",
            "image": f"{SITE}/img/icon-370.png", "sameAs": [ITCH, GITHUB, f"{SITE}/"]}


# ---------- portada

def card(app, lang):
    a, u = info(app, lang), UI[lang]
    # Desde la portada, la descarga para Mac pasa por los pasos de instalación, que hacen falta para abrirla.
    a["buttons"] = [(b[0], path(lang, app) + "#mac", *b[2:]) if b[1] == MAC_FILES.get(app) else b for b in a["buttons"]]
    kind = f'\n        <p class="kind">{escape(a["subtitle"])}</p>' if app in ("studiario", "pdf", "img", "phonevision") else ""
    # El enlace nombra la app: Google pide textos de enlace que se entiendan por sí solos.
    sep, short = {"ja": "：", "fr": " : "}.get(lang, ": "), SEO[lang][app].split(" | ")[1]
    more = f'<a href="{path(lang, app)}">{escape(u["learn_more"] + sep + short)} ›</a>' + more_links(a)
    return f"""      <article class="card" id="{SLUG[app]}">
        <a class="card-head" href="{path(lang, app)}">{pic(a["icon"], a["name"], 96)}
        <h3>{escape(a["name"])}</h3></a>{kind}
        <p class="platforms">{a["platforms"]}</p>
        <p class="desc">{escape(a["promo"])}</p>
        <ul class="chips">{chips(a["chips"], a["hot"])}</ul>
        <p class="links">{buttons(a)}</p>
        <p class="more">{more}</p>
        <ul class="tags">{tags(a["keywords"][:6])}</ul>
      </article>"""


def home(lang):
    t = T[lang]
    title, desc = f"{SEO[lang]['home']} | AngelF", SEO[lang]["desc"]
    apps = [app_ld(app, lang, info(app, lang)) for app in ORDER]
    ld = [{"@type": "WebPage", "@id": url(lang) + "#page", "url": url(lang), "name": title,
           "description": desc, "inLanguage": lang, "isPartOf": {"@id": f"{SITE}/#site"}, "about": ME,
           "primaryImageOfPage": {"@type": "ImageObject", "url": f"{SITE}/img/og.jpg", "width": 1200, "height": 630},
           "dateModified": UPDATED},
          person_node(),
          {"@type": "ItemList", "name": t["all_projects"],
           "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": a} for i, a in enumerate(apps)]}]
    if lang == "en":
        ld.insert(0, site_node())  # Nombre del sitio en Google: solo cuenta en la portada raíz.
    return head(lang, None, title, desc, "og.jpg", 1200, 630, "image/jpeg", title,
                "summary_large_image", ld) + f"""<header class="hero">
  <canvas aria-hidden="true" style="position:absolute;inset:0;z-index:-1;width:100%;height:100%"></canvas>
  <noscript><picture class="hero-bg">
    <source type="image/avif" srcset="/img/banner-800.avif 800w, /img/banner-1600.avif 1600w, /img/banner-2048.avif 2048w" sizes="100vw">
    <img src="/img/banner-1600.jpg" srcset="/img/banner-800.jpg 800w, /img/banner-1600.jpg 1600w" sizes="100vw" alt="" width="1600" height="900">
  </picture></noscript>
  <div class="hero-in">
    {pic("avatar", "AngelF", 128, "avatar", lazy=False)}
    <h1>AngelF <span class="tagline">{escape(SEO[lang]["home"])}</span></h1>
    <p class="lead">{escape(t["lead"])}</p>
    <p class="hero-links"><a href="{ITCH}"{EXT} rel="me noopener">itch.io ↗</a><a href="{GITHUB}"{EXT} rel="me noopener">GitHub ↗</a></p>
  </div>
</header>
<script src="{versioned("portada.js")}" defer></script>
<main>
  <section>
    <h2>{escape(t["h_apps"])}</h2>
    <div class="grid">
{card("studiario", lang)}
{card("pdf", lang)}
{card("img", lang)}
{card("phonevision", lang)}
    </div>
  </section>
  <section>
    <h2>{escape(t["h_tools"])}</h2>
    <div class="grid">
{card("pixel", lang)}
{card("svg", lang)}
    </div>
  </section>
</main>
""" + footer(lang)


# ---------- página propia de cada app

def app_page(app, lang):
    t, u, a = T[lang], UI[lang], info(app, lang)
    body, intro, features = describe(a["desc"])
    phrase = SEO[lang][app]
    size = 256 if app == "phonevision" else 512  # píxeles del PNG de img/
    desc = SEO[lang][f"{app}_desc"]
    alt = f"{a['name']}: {a['subtitle']}"
    # Safari en iPhone y iPad muestra arriba el icono de la app y el botón para abrir la App Store.
    banner = f'<meta name="apple-itunes-app" content="app-id={IMG_STORE.rsplit("id", 1)[1]}">\n' if app == "img" else ""
    install = ""
    if app in MAC_FILES:
        label, heading, *steps, note = MAC[lang]
        install = (f'<section class="faq" id="mac">\n<h2>{escape(heading)}</h2>\n<ol>{"".join(f"<li>{escape(x)}</li>" for x in steps)}</ol>\n'
                   f'<p>{escape(note)}</p>\n<p class="links"><a class="btn" href="{MAC_FILES[app]}">{escape(label)}</a></p>\n</section>\n')
    faq = "".join(f"<h3>{escape(q)}</h3><p>{escape(x)}</p>" for q, x in FAQ[lang][app])
    title = SEO[lang][app]
    tagline = a["subtitle"] if app == "img" else title.split(" | ")[0]
    ld = [{"@type": "WebPage", "@id": url(lang, app) + "#page", "url": url(lang, app), "name": title,
           "description": desc, "inLanguage": lang, "isPartOf": {"@id": f"{SITE}/#site"},
           "about": {"@id": url(lang, app) + "#app"}, "author": ME, "dateModified": UPDATED,
           "breadcrumb": {"@id": url(lang, app) + "#crumbs"},
           "primaryImageOfPage": {"@type": "ImageObject", "url": f"{SITE}/img/{a['icon']}.png", "width": size, "height": size}},
          {"@type": "BreadcrumbList", "@id": url(lang, app) + "#crumbs", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "AngelF", "item": url(lang)},
              {"@type": "ListItem", "position": 2, "name": a["name"], "item": url(lang, app)}]},
          app_ld(app, lang, a, features), person_node()]
    others = "".join(
        f'<li><a href="{path(lang, o)}">{pic(info(o, lang)["icon"], "", 56, "icon sm")}'
        f'<span><b>{escape(info(o, lang)["name"])}</b><small>{escape(info(o, lang)["subtitle"])}</small></span></a></li>'
        for o in ORDER if o != app)
    support = f'<section class="support" id="support">\n{SUPPORT_EN}</section>\n' if (app, lang) == ("studiario", "en") else ""
    if app == "img":  # página de soporte de la app en App Store Connect
        mail = f'<a href="mailto:{EMAIL}?subject=IMG%20Measures">{EMAIL}</a>'
        support = (f'<section class="support" id="contact">\n<h2>{escape(t["support"])}</h2>\n'
                   f'<p>{escape(IMG_SUPPORT[lang]).replace("{email}", mail)}</p>\n</section>\n')
    guide = ('<a href="/studiario/Studiario%20User%20Guide.pdf">User guide (PDF) ›</a>'
             if (app, lang) == ("studiario", "en") else "")
    more = more_links(a) + guide
    return head(lang, app, title, desc, f"{a['icon']}.png", size, size, "image/png", alt, "summary", ld, banner) + f"""<main class="app">
  <nav class="crumbs" aria-label="breadcrumb"><a href="{path(lang)}">AngelF</a> › <span aria-current="page">{escape(a["name"])}</span></nav>
  <header class="app-hero">
    {pic(a["icon"], alt, 128, "icon lg", lazy=False)}
    <h1>{escape(a["name"])} <span class="kind">{escape(tagline)}</span></h1>
    <p class="platforms">{a["platforms"]}</p>
    <ul class="chips">{chips(a["chips"], a["hot"])}</ul>
    <p class="links">{buttons(a)}</p>""" + (f'\n    <p class="more">{more}</p>' if more else "") + f"""
  </header>
  <article class="about">
{body}
  </article>
{install}  <section class="faq">
    <h2>{escape(FAQ[lang]["h"])}</h2>
    {faq}
  </section>
  <section class="get">
    <h2>{escape(u["get"])}</h2>
    <p class="desc">{escape(a["promo"])}</p>
    <p class="links">{buttons(a)}</p>
    <ul class="tags">{tags(a["keywords"])}</ul>
  </section>
{support}  <section class="others">
    <h2>{escape(u["more_apps"])}</h2>
    <ul class="mini-list">{others}</ul>
  </section>
</main>
""" + footer(lang, app)


# ---------- políticas de privacidad de IMG Medidas y PDF Simple

IMG_PRIVACY_CSS = """body{font-family:-apple-system,system-ui,sans-serif;max-width:720px;margin:40px auto;padding:0 20px;line-height:1.6;color:#1d1d1f}.n{font-size:.9em}.n a{margin-inline-end:1em;display:inline-block}a{color:#0b6b5e}@media(prefers-color-scheme:dark){body{background:#111;color:#eee}.u{color:#a5a5aa}a{color:#6fd6c5}}h1{font-size:clamp(1.5em,8vw,2em);line-height:1.2;hyphens:auto;overflow-wrap:anywhere}h2{margin-top:1.6em;font-size:1.2em}li{margin:.4em 0}.u{color:#6e6e73}"""


PDF_PRIVACY_CSS = IMG_PRIVACY_CSS.replace("#0b6b5e", "#b3261e").replace("#6fd6c5", "#ff9d94") + (
    "p{overflow-wrap:anywhere}@media(prefers-color-scheme:dark){.u{color:#a5a5aa}}")
# PDF Simple no está en ruso; en cambio, está en sueco, finés, vietnamita y chino tradicional, que el resto
# de la web no tiene.
PDF_LANGS = [l for l in LANGS if l != "ru"]
PDF_LANGS[PDF_LANGS.index("nb") + 1:PDF_LANGS.index("nb") + 1] = ["sv", "fi"]
PDF_LANGS += ["vi", "zh-Hant"]
PDF_NATIVE = dict(NATIVE, sv="Svenska", fi="Suomi", vi="Tiếng Việt", **{"zh-Hant": "繁體中文"})
PDF_LOCALE = dict(LOCALE, sv="sv_SE", fi="fi_FI", vi="vi_VN", **{"zh-Hant": "zh_TW"})
PDF_APPSTORE = {"sv": "Visa i App Store", "fi": "Näytä App Storessa", "vi": "Xem trên App Store", "zh-Hant": "在App Store上檢視"}


def pdf_page(lang):
    return ("/" if lang == "en" else f"/{lang}/") + "pdf-simple/privacy.html"


def img_privacy(lang):
    return privacy_html(lang, "img-privacy", LANGS, NATIVE, LOCALE, lambda l: path(l, "img") + "privacy.html",
                        "img-medidas", "iPhone · iPad", IMG_PRIVACY_CSS, lambda app: (path(lang, "img"), "‹ " + app))


def pdf_privacy(lang):
    home = path(lang if lang in LANGS else "en", "pdf")  # la página de la app no está en los cuatro idiomas de más
    store = (PDF_STORE, PDF_APPSTORE.get(lang) or T[lang]["appstore"]) if PDF_PUBLISHED else None
    return privacy_html(lang, "pdf-privacy", PDF_LANGS, PDF_NATIVE, PDF_LOCALE, pdf_page,
                        "pdf-simple", "Mac · iPhone · iPad", PDF_PRIVACY_CSS, lambda app: (home, "‹ " + app), store)


def privacy_html(lang, folder, languages, native, locale, address, icon, platforms, css, back, store=None):
    """Página a partir de tools/<folder>/<código>.txt: apartados separados por una línea en blanco, con el
    título en la primera línea; las líneas que empiezan por «- » forman una lista."""
    blocks = [b.split("\n") for b in (ROOT / f"tools/{folder}/{lang}.txt").read_text().strip().split("\n\n")]
    (heading, updated), sections = blocks[0], blocks[1:]
    title = re.sub(r"\s*\(.*\)$", "", heading)
    app = title.split(" — ")[0]
    desc = re.split(r"(?<=[.。])\s*", sections[0][1])[0]

    def rich(text):
        text = re.sub(r"[\w.]+@[\w.]+\w", lambda m: f'<a href="mailto:{m[0]}">{m[0]}</a>', escape(text))
        return re.sub(r"https://[\w./-]+", lambda m: f'<a href="{m[0]}">{m[0]}</a>', text)

    def item(line):
        label, colon, rest = re.match(r"- (.*?)( ?[:：])(.*)", line).groups()
        return f"<li><b>{escape(label)}{colon}</b>{rich(rest)}</li>"

    body = ""
    for name, *lines in sections:
        body += f"<h2>{escape(name)}</h2>\n"
        items = [x for x in lines if x.startswith("- ")]
        body += "<ul>" + "".join(map(item, items)) + "</ul>\n" if items else ""
        body += "".join(f"<p>{rich(x)}</p>\n" for x in lines if x not in items)
    page = {l: SITE + address(l) for l in languages}
    back_to, back_text = back(app)
    links = f'<a href="{back_to}">{escape(back_text)}</a>' + (f'<a href="{store[0]}">{escape(store[1])}</a>' if store else "")
    alts = "".join(f'<link rel="alternate" hreflang="{l}" href="{page[l]}">' for l in languages)
    langs = "".join(f'<a href="{address(l)}" hreflang="{l}" lang="{l}">{native[l]}</a>' for l in languages if l != lang)
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{escape(title)}</title><meta name="description" content="{escape(desc)}"><link rel="canonical" href="{page[lang]}">{alts}<link rel="alternate" hreflang="x-default" href="{page["en"]}"><link rel="icon" href="/favicon.ico" sizes="16x16 32x32 48x48"><link rel="apple-touch-icon" href="/img/apple-touch-icon.png"><meta property="og:type" content="website"><meta property="og:site_name" content="AngelF"><meta property="og:title" content="{escape(title)}"><meta property="og:description" content="{escape(desc)}"><meta property="og:url" content="{page[lang]}"><meta property="og:image" content="{SITE}/img/{icon}.png"><meta property="og:locale" content="{locale[lang]}"><meta name="color-scheme" content="light dark"><meta name="twitter:card" content="summary"><style>{css}</style></head><body>
<p class="n">{links}</p>
<h1>{escape(title)}</h1>
<p class="u">{escape(updated)} · {platforms}</p>
{body}<hr><p class="n">{langs}</p>
</body></html>
"""


# ---------- sitemap

def sitemap():
    entries = []
    for app in [None] + ORDER:
        alts = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{l}" href="{url(l, app)}"/>' for l in LANGS)
        alts += f'\n    <xhtml:link rel="alternate" hreflang="x-default" href="{url("en", app)}"/>'
        entries += [f"  <url>\n    <loc>{url(l, app)}</loc>\n    <lastmod>{UPDATED}</lastmod>{alts}\n  </url>" for l in LANGS]
    langs = [l for l in LANGS if l != "ru"]
    alts = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{h}" href="{SITE}/{privacy_page(l)}"/>'
                   for h, l in [(l, l) for l in langs] + [("x-default", "en")])
    entries += [f"  <url>\n    <loc>{SITE}/{privacy_page(l)}</loc>\n    <lastmod>{PRIVACY_UPDATED}</lastmod>{alts}\n  </url>" for l in langs]
    alts = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{h}" href="{url(l, "img")}privacy.html"/>'
                   for h, l in [(l, l) for l in LANGS] + [("x-default", "en")])
    entries += [f"  <url>\n    <loc>{url(l, 'img')}privacy.html</loc>\n    <lastmod>{IMG_PRIVACY_UPDATED}</lastmod>{alts}\n  </url>" for l in LANGS]
    alts = "".join(f'\n    <xhtml:link rel="alternate" hreflang="{h}" href="{SITE}{pdf_page(l)}"/>'
                   for h, l in [(l, l) for l in PDF_LANGS] + [("x-default", "en")])
    entries += [f"  <url>\n    <loc>{SITE}{pdf_page(l)}</loc>\n    <lastmod>{PDF_PRIVACY_UPDATED}</lastmod>{alts}\n  </url>" for l in PDF_LANGS]
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
            + "\n".join(entries) + "\n</urlset>\n")


def write(f, text):
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(text)


n = 0
for lang in LANGS:
    write(out_file(lang), home(lang))
    n += 1
    for app in ORDER:
        write(out_file(lang, app), app_page(app, lang))
        n += 1
    write(ROOT / path(lang, "img").lstrip("/") / "privacy.html", img_privacy(lang))
    n += 1
for lang in PDF_LANGS:
    write(ROOT / pdf_page(lang).lstrip("/"), pdf_privacy(lang))
    n += 1
write(ROOT / "sitemap.xml", sitemap())
write(ROOT / "robots.txt", f"User-agent: *\nAllow: /\nDisallow: /tools/\n\nSitemap: {SITE}/sitemap.xml\n")
print(f"{n} páginas, sitemap.xml y robots.txt")
