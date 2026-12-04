import html
import json
import os
from datetime import date

DOMINI = "https://mulhacen.cat"
LLENGUES = ("ca", "es", "en")
PAGINES = {"ca": "/noticies/", "es": "/es/noticias/", "en": "/en/news/"}
INICI = {"ca": "/", "es": "/es/", "en": "/en/"}
LOCALE = {"ca": "ca_ES", "es": "es_ES", "en": "en_GB"}
TEXTOS = {
    "ca": {"h1": "Notícies", "tornar": "← Tornar a la web", "idioma": "Canviar idioma",
           "desc": "Les notícies de la Peixateria Mulhacén de Castelldefels."},
    "es": {"h1": "Noticias", "tornar": "← Volver a la web", "idioma": "Cambiar idioma",
           "desc": "Las noticias de la Peixateria Mulhacén de Castelldefels."},
    "en": {"h1": "News", "tornar": "← Back to the website", "idioma": "Change language",
           "desc": "News from Peixateria Mulhacén in Castelldefels."},
}
MESOS = {
    "ca": ["de gener", "de febrer", "de març", "d'abril", "de maig", "de juny", "de juliol", "d'agost",
           "de setembre", "d'octubre", "de novembre", "de desembre"],
    "es": ["de enero", "de febrero", "de marzo", "de abril", "de mayo", "de junio", "de julio", "de agosto",
           "de septiembre", "de octubre", "de noviembre", "de diciembre"],
    "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
           "November", "December"],
}
CSS = """:root{--cream:#F2E8D8;--paper:#FBF6EC;--ink:#2B1A10;--ink-soft:#5E4936;--gold-deep:#6E4824;--line:rgba(43,26,16,0.15)}
*{box-sizing:border-box}
body{margin:0;background:var(--cream);color:var(--ink);font:16px/1.65 "Libre Franklin",sans-serif;-webkit-font-smoothing:antialiased}
.top{background:rgba(242,232,216,0.92);border-bottom:1px solid var(--line)}
.top-in{max-width:1120px;margin:0 auto;padding:12px clamp(20px,5vw,56px);display:flex;align-items:center;justify-content:space-between;gap:16px}
.top img{display:block;height:52px;width:auto;border-radius:3px;box-shadow:0 2px 6px rgba(43,26,16,0.35),0 0 0 1px rgba(43,26,16,0.25)}
.idiomes{display:flex;gap:4px;padding:3px;border:1px solid var(--line);border-radius:20px;background:var(--paper)}
.idiomes a{padding:5px 12px;border-radius:16px;font-size:12px;font-weight:800;letter-spacing:0.04em;color:var(--ink-soft);text-decoration:none}
.idiomes a[aria-current]{background:#E6D5BA;color:var(--ink)}
main{max-width:760px;margin:0 auto;padding:clamp(32px,6vw,64px) clamp(20px,5vw,40px) 72px}
h1,h2{font-family:"Playfair Display",Georgia,serif;font-weight:500;letter-spacing:-0.01em;text-wrap:balance;margin:0}
h1{font-size:clamp(34px,6vw,48px);margin-bottom:28px}
article{background:var(--paper);border:1px solid var(--line);border-radius:16px;overflow:hidden;margin-bottom:28px}
article .cos{padding:22px clamp(18px,4vw,30px) 28px}
article time{font-size:12.5px;font-weight:700;letter-spacing:0.14em;text-transform:uppercase;color:var(--gold-deep)}
h2{font-size:clamp(26px,4.5vw,34px);margin:6px 0 12px}
article p{margin:0;color:var(--ink-soft)}
article a{color:var(--gold-deep)}
article img{display:block;width:100%;height:auto}
.tornar{display:inline-block;font-weight:600;color:var(--gold-deep)}"""


def carrega(arrel):
    with open(os.path.join(arrel, "noticies.json"), encoding="utf-8") as f:
        return sorted(json.load(f), key=lambda n: n["data"], reverse=True)


def ultima(arrel):
    return carrega(arrel)[0]["data"]


def data_text(iso, lang):
    d = date.fromisoformat(iso)
    mes = MESOS[lang][d.month - 1]
    return f"{d.day} {mes} {d.year}"


def article(n, lang):
    f, t = n["foto"], n[lang]
    alt = html.escape(t["alt"], quote=True)
    return (
        f'<article>\n<a href="{f["1600"]}"><img src="{f["800"]}" srcset="{f["800"]} 800w, {f["1600"]} 1600w" '
        f'sizes="(max-width:760px) 100vw, 760px" width="{f["ample"]}" height="{f["alt"]}" alt="{alt}"></a>\n'
        f'<div class="cos"><time datetime="{n["data"]}">{data_text(n["data"], lang)}</time>'
        f'<h2>{html.escape(t["titol"])}</h2>\n<p>{t["text"]}</p></div>\n</article>'
    )


def pagina(noticies, lang):
    tx = TEXTOS[lang]
    url = DOMINI + PAGINES[lang]
    primera = noticies[0]
    titol = html.escape(f'{tx["h1"]} · Peixateria Mulhacén', quote=True)
    desc = html.escape(f'{primera[lang]["titol"]} {tx["desc"]}', quote=True)
    foto = f'{DOMINI}/{primera["foto"]["1600"]}'
    alternates = "".join(f'<link rel="alternate" hreflang="{l}" href="{DOMINI}{PAGINES[l]}">' for l in LLENGUES)
    alternates += f'<link rel="alternate" hreflang="x-default" href="{DOMINI}{PAGINES["ca"]}">'
    selector = "".join(
        f'<a href="{PAGINES[l]}" hreflang="{l}" lang="{l}"' + (' aria-current="page"' if l == lang else "") + f'>{l.upper()}</a>'
        for l in LLENGUES)
    return (
        f'<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><base href="/"><meta name="viewport" content="width=device-width,initial-scale=1">'
        f'<title>{titol}</title><link rel="canonical" href="{url}">{alternates}'
        '<link rel="preload" href="/fonts/playfair-display-normal-latin.woff2" as="font" type="font/woff2" crossorigin>'
        '<link rel="preload" href="/fonts/libre-franklin-normal-latin.woff2" as="font" type="font/woff2" crossorigin>'
        '<link rel="stylesheet" href="/fonts/fonts.css"><link rel="icon" href="favicon.ico" sizes="48x48">'
        '<link rel="icon" type="image/png" sizes="32x32" href="img/favicon-32.png">'
        '<link rel="icon" type="image/png" sizes="192x192" href="img/icon-192.png">'
        '<link rel="apple-touch-icon" href="img/apple-touch-icon.png"><meta name="theme-color" content="#2C1D14">'
        f'<meta name="description" content="{desc}"><meta property="og:type" content="website">'
        f'<meta property="og:locale" content="{LOCALE[lang]}"><meta property="og:site_name" content="Peixateria Mulhacén">'
        f'<meta property="og:title" content="{titol}"><meta property="og:description" content="{desc}">'
        f'<meta property="og:url" content="{url}"><meta property="og:image" content="{foto}">'
        f'<meta property="og:image:width" content="1600"><meta property="og:image:height" content="1204">'
        f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{foto}">'
        f'<style>\n{CSS}\n</style><script data-goatcounter="https://mulhacen.goatcounter.com/count" async src="js/count.js"></script></head><body>\n'
        f'<header class="top"><div class="top-in"><a href="{INICI[lang]}"><img src="img/mulhacen-logo.webp" width="900" height="595" alt="Peixateria Mulhacén"></a>'
        f'<nav class="idiomes" aria-label="{tx["idioma"]}">{selector}</nav></div></header>\n'
        f'<main>\n<h1>{tx["h1"]}</h1>\n' + "\n".join(article(n, lang) for n in noticies) +
        f'\n<a class="tornar" href="{INICI[lang]}">{tx["tornar"]}</a>\n</main>\n</body></html>\n'
    )


def genera(arrel):
    noticies = carrega(arrel)
    sortida = {PAGINES[l].strip("/") + "/index.html": pagina(noticies, l) for l in LLENGUES}
    return sortida, [[(l, PAGINES[l]) for l in LLENGUES]]
