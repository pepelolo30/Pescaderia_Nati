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
           "desc": "Les notícies de la Peixateria Mulhacén de Castelldefels.",
           "like": "M'agrada", "gracies": "Gràcies!", "ig": "Dona'ns també un m'agrada a Instagram"},
    "es": {"h1": "Noticias", "tornar": "← Volver a la web", "idioma": "Cambiar idioma",
           "desc": "Las noticias de la Peixateria Mulhacén de Castelldefels.",
           "like": "Me gusta", "gracies": "¡Gracias!", "ig": "Danos también un me gusta en Instagram"},
    "en": {"h1": "News", "tornar": "← Back to the website", "idioma": "Change language",
           "desc": "News from Peixateria Mulhacén in Castelldefels.",
           "like": "Like", "gracies": "Thanks!", "ig": "Like it on Instagram too"},
}
MESOS = {
    "ca": ["de gener", "de febrer", "de març", "d'abril", "de maig", "de juny", "de juliol", "d'agost",
           "de setembre", "d'octubre", "de novembre", "de desembre"],
    "es": ["de enero", "de febrero", "de marzo", "de abril", "de mayo", "de junio", "de julio", "de agosto",
           "de septiembre", "de octubre", "de noviembre", "de diciembre"],
    "en": ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October",
           "November", "December"],
}
CSS = """article audio{display:block;width:100%;margin:14px 0 4px}
:root{--cream:#F2E8D8;--paper:#FBF6EC;--ink:#2B1A10;--ink-soft:#5E4936;--gold-deep:#6E4824;--line:rgba(43,26,16,0.15)}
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
.tornar{display:inline-block;font-weight:600;color:var(--gold-deep)}
.like{display:flex;align-items:center;gap:12px;margin-top:16px}
.like-btn{display:inline-flex;align-items:center;gap:8px;padding:8px 16px;border:1px solid var(--gold-deep);border-radius:999px;background:transparent;color:var(--gold-deep);font:700 14px "Libre Franklin",sans-serif;cursor:pointer}
.like-btn:focus-visible{outline:2px solid var(--gold-deep);outline-offset:2px}
.like-btn svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2}
.like-btn[aria-pressed="true"]{color:#B3202A;border-color:#B3202A}
.like-btn[aria-pressed="true"] svg{fill:#B3202A;animation:likePop .45s ease-out}
@keyframes likePop{0%{transform:scale(1)}40%{transform:scale(1.35)}100%{transform:scale(1)}}
@media (prefers-reduced-motion:reduce){.like-btn[aria-pressed="true"] svg{animation:none}}
.like-g{font-size:14px;color:var(--ink-soft)}
.ig{display:inline-flex;align-items:center;gap:8px;margin-top:10px;margin-bottom:-2px;padding:2px 0;font-size:14px}
.ig svg{width:18px;height:18px;fill:none;stroke:currentColor;stroke-width:2}
@media (max-width:600px){.top-in{padding-top:8px;padding-bottom:8px}.top img{height:44px}main{padding-top:16px}h1{font-size:28px;margin-bottom:12px}article img{aspect-ratio:16/10;object-fit:cover;object-position:50% 20%}article .cos{padding:14px 18px 18px}h2{font-size:23px;margin:2px 0 8px}article p{font-size:15px;line-height:1.5}.like{margin-top:12px}.ig{margin-top:6px}}"""
JS = r"""(function(){
var KEY=function(id){return 'like:'+id};
document.querySelectorAll('.like-btn').forEach(function(b){
var id=b.getAttribute('data-id'),n=b.querySelector('.like-n'),g=b.parentNode.querySelector('.like-g'),total=0,ok=false;
function marca(){b.setAttribute('aria-pressed','true')}
try{if(localStorage.getItem(KEY(id)))marca()}catch(e){}
fetch('https://mulhacen.goatcounter.com/counter/'+encodeURIComponent('like/'+id)+'.json?t='+Date.now(),{cache:'no-store'}).then(function(r){
if(r.status===404){ok=true;total=0;n.textContent='0';return}
if(!r.ok)throw 0;
return r.json().then(function(j){ok=true;n.textContent=j.count;total=parseInt(String(j.count).replace(/\D/g,''),10)||0})
}).catch(function(){ok=false;n.textContent=''});
b.addEventListener('click',function(){
if(b.getAttribute('aria-pressed')==='true')return;
marca();
try{localStorage.setItem(KEY(id),'1')}catch(e){}
try{if(window.goatcounter&&window.goatcounter.count)window.goatcounter.count({path:'like/'+id,title:'like '+id,event:true})}catch(e){}
if(ok){total++;n.textContent=total.toLocaleString(document.documentElement.lang)}
g.textContent=b.getAttribute('data-gracies');
setTimeout(function(){g.textContent=''},3000);
})})})();"""



def carrega(arrel):
    with open(os.path.join(arrel, "noticies.json"), encoding="utf-8") as f:
        return sorted(json.load(f), key=lambda n: n["data"], reverse=True)


def ultima(arrel):
    return carrega(arrel)[0]["data"]


def data_text(iso, lang):
    d = date.fromisoformat(iso)
    mes = MESOS[lang][d.month - 1]
    return f"{d.day} {mes} {d.year}"


COR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21s-8-5.2-8-11a4.5 4.5 0 0 1 8-2.8A4.5 4.5 0 0 1 20 10c0 5.8-8 11-8 11z"/></svg>'
INSTA = ('<svg viewBox="0 0 24 24" aria-hidden="true"><rect x="3" y="3" width="18" height="18" rx="5"/>'
         '<circle cx="12" cy="12" r="4"/><circle cx="17.5" cy="6.5" r="0.8"/></svg>')


def like(n, lang):
    tx = TEXTOS[lang]
    ig = ""
    if n.get("instagram"):
        ig = (f'\n<a class="ig" href="{html.escape(n["instagram"], quote=True)}" target="_blank" rel="noopener">'
              f'{INSTA}{tx["ig"]}</a>')
    return (f'\n<div class="like"><button type="button" class="like-btn" data-id="{html.escape(n["id"], quote=True)}" '
            f'data-gracies="{html.escape(tx["gracies"], quote=True)}" aria-pressed="false">{COR}'
            f'<span>{tx["like"]}</span><span class="like-n"></span></button><span class="like-g" role="status"></span></div>{ig}')


def article(n, lang):
    f, t = n["foto"], n[lang]
    alt = html.escape(t["alt"], quote=True)
    audio = f'\n<audio controls preload="none" src="/{html.escape(n["audio"], quote=True)}"></audio>' if n.get("audio") else ""
    return (
        f'<article>\n<a href="{f["1600"]}"><img src="{f["800"]}" srcset="{f["800"]} 800w, {f["1200"] + " 1200w, " if f.get("1200") else ""}{f["1600"]} 1600w" '
        f'sizes="(max-width:760px) 100vw, 760px" width="{f["ample"]}" height="{f["alt"]}" alt="{alt}"></a>\n'
        f'<div class="cos"><time datetime="{n["data"]}">{data_text(n["data"], lang)}</time>'
        f'<h2>{html.escape(t["titol"])}</h2>\n<p>{t["text"]}</p>{audio}{like(n, lang)}</div>\n</article>'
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
        f'<header class="top"><div class="top-in"><a href="{INICI[lang]}"><img src="img/mulhacen-logo-360.webp" width="900" height="595" alt="Peixateria Mulhacén"></a>'
        f'<nav class="idiomes" aria-label="{tx["idioma"]}">{selector}</nav></div></header>\n'
        f'<main>\n<h1>{tx["h1"]}</h1>\n' + "\n".join(article(n, lang) for n in noticies) +
        f'\n<a class="tornar" href="{INICI[lang]}">{tx["tornar"]}</a>\n</main>\n<script>{JS}</script><script src="/js/nadal.js" defer></script>\n</body></html>\n'
    )


def genera(arrel):
    noticies = carrega(arrel)
    sortida = {PAGINES[l].strip("/") + "/index.html": pagina(noticies, l) for l in LLENGUES}
    return sortida, [[(l, PAGINES[l]) for l in LLENGUES]]
