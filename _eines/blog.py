import json
from urllib.parse import quote

from landings import DOMICILI, DOMINI, INICI, WA, data_llarga, e, marc, on_som

INDEX = {
    "ca": {"url": "/blog/", "title": "Blog · Peixateria Mulhacén, Castelldefels", "h1": "Blog",
           "desc": "Vídeos i consells de la Peixateria Mulhacén de Castelldefels per netejar, preparar i cuinar el peix i el marisc.",
           "intro": "Et mostrem com treballem el peix i el marisc a la botiga.", "llegir": "Veure els vídeos →"},
    "es": {"url": "/es/blog/", "title": "Blog · Pescadería Mulhacén, Castelldefels", "h1": "Blog",
           "desc": "Vídeos y consejos de la Pescadería Mulhacén de Castelldefels para limpiar, preparar y cocinar el pescado y el marisco.",
           "intro": "Te enseñamos cómo trabajamos el pescado y el marisco en la tienda.", "llegir": "Ver los vídeos →"},
    "en": {"url": "/en/blog/", "title": "Blog · Mulhacén Fishmonger, Castelldefels", "h1": "Blog",
           "desc": "Videos and tips from Mulhacén Fishmonger in Castelldefels on cleaning, preparing and cooking fish and seafood.",
           "intro": "See how we prepare fish and seafood at the shop.", "llegir": "Watch the videos →"},
}

ENTRADES = [{
    "data": "2026-12-30",
    "portada": "pop-3-resultat",
    "videos": [("pop-1-buidar", 464, 832, 66), ("pop-2-raspallar", 464, 832, 74), ("pop-3-resultat", 576, 1024, 8)],
    "ca": {
        "url": "/blog/com-netejar-un-pop/",
        "title": "Com netejar un pop pas a pas (amb vídeos) · Mulhacén",
        "desc": "Com netegem el pop a la Peixateria Mulhacén de Castelldefels: buidar el cap, treure els ulls i raspallar ventosa per ventosa. Tres vídeos, fins al resultat final.",
        "h1": "Com netejar un pop, pas a pas",
        "intro": "T'ensenyem com preparem a la botiga els pops de tres quilos, tres quilos i mig: des que arriben fins que surten cuits. Sempre que la logística ens ho permet, els comprem a la confraria de pescadors de Vilanova.",
        "passos": [("1. Buidar el cap i treure els ulls", "Primer es buida el cap. Després es treuen els ulls i, per acabar, la boca, que és al centre de les potes."),
                   ("2. Raspallar ventosa per ventosa", "Amb un raspallet, pota per pota i ventosa per ventosa, fins que quedi ben blanc."),
                   ("3. El resultat", "Així queden els pops un cop nets i cuits.")],
        "nota": "Els vídeos són en castellà.",
        "wa": "Hola, voldria encarregar un pop.", "waBtn": "Encarregar un pop per WhatsApp",
        "ctaTitle": "El vols ja net?", "cta": "Encarrega'ns el pop i te'l netegem nosaltres.",
    },
    "es": {
        "url": "/es/blog/como-limpiar-un-pulpo/",
        "title": "Cómo limpiar un pulpo paso a paso (con vídeos) · Mulhacén",
        "desc": "Cómo limpiamos el pulpo en la Pescadería Mulhacén de Castelldefels: vaciar la cabeza, quitar los ojos y cepillar ventosa por ventosa. Tres vídeos, hasta el resultado final.",
        "h1": "Cómo limpiar un pulpo, paso a paso",
        "intro": "Te enseñamos cómo preparamos en la tienda los pulpos de tres kilos, tres kilos y medio: desde que llegan hasta que salen cocidos. Siempre que la logística nos lo permite, los compramos en la cofradía de pescadores de Vilanova.",
        "passos": [("1. Vaciar la cabeza y quitar los ojos", "Primero se vacía la cabeza. Después se quitan los ojos y, por último, la boca, que está en el centro de las patas."),
                   ("2. Cepillar ventosa por ventosa", "Con un cepillito, pata por pata y ventosa por ventosa, hasta que quede bien blanco."),
                   ("3. El resultado", "Así quedan los pulpos una vez limpios y cocidos.")],
        "nota": "",
        "wa": "Hola, querría encargar un pulpo.", "waBtn": "Encargar un pulpo por WhatsApp",
        "ctaTitle": "¿Lo quieres ya limpio?", "cta": "Encárganos el pulpo y te lo limpiamos nosotros.",
    },
    "en": {
        "url": "/en/blog/how-to-clean-an-octopus/",
        "title": "How to clean an octopus step by step (videos) · Mulhacén",
        "desc": "How we clean octopus at Mulhacén Fishmonger in Castelldefels: empty the head, remove the eyes and brush sucker by sucker. Three videos, through to the final result.",
        "h1": "How to clean an octopus, step by step",
        "intro": "See how we prepare octopuses of 3 to 3.5 kilos at the shop, from arrival to cooked. Whenever logistics allow, we buy them at the fishermen's guild in Vilanova.",
        "passos": [("1. Empty the head and remove the eyes", "First, empty the head. Then remove the eyes and, finally, the mouth, in the centre of the arms."),
                   ("2. Brush sucker by sucker", "With a small brush, arm by arm and sucker by sucker, until it is nice and white."),
                   ("3. The result", "This is how the octopuses look once cleaned and cooked.")],
        "nota": "The videos are in Spanish.",
        "wa": "Hi, I'd like to order an octopus.", "waBtn": "Order an octopus on WhatsApp",
        "ctaTitle": "Want it ready cleaned?", "cta": "Order your octopus and we'll clean it for you.",
    },
}]

CSS = """<style>
.entrada{max-width:680px}
.entrada h1{margin-top:28px}
.pas{padding:28px 0}
.pas p{margin:0 0 16px;max-width:60ch}
.pas video{display:block;width:100%;max-width:400px;height:auto;border-radius:8px;background:#000;box-shadow:0 12px 28px rgba(43,26,16,.25)}
.targetes{display:grid;grid-template-columns:repeat(auto-fill,minmax(260px,1fr));gap:20px;margin:28px 0 48px}
.targeta{display:block;background:var(--paper);border:1px solid var(--line);border-radius:12px;overflow:hidden;text-decoration:none}
.targeta img{width:100%;aspect-ratio:4/3;object-fit:cover}
.targeta div{padding:16px 18px 20px}
.targeta h2{font-size:23px;margin:4px 0 10px}
.targeta span{font-weight:700;color:var(--gold-deep)}
</style>"""


def data_text(iso, lang):
    return f"{data_llarga(iso, lang)} {iso[:4]}"


def pagina_entrada(entrada, lang, T):
    pagines = {l: {**DOMICILI[l], **entrada[l]} for l in INICI}
    p = pagines[lang]
    wa = f"https://wa.me/{WA}?text={quote(p['wa'])}"
    passos, ld = "", []
    for (nom, ample, alt, segons), (titol, text) in zip(entrada["videos"], p["passos"]):
        passos += f"""
    <section class="pas">
      <h2>{e(titol)}</h2>
      <p>{e(text)}</p>
      <video controls playsinline preload="none" poster="/video/blog/{nom}.webp" width="{ample}" height="{alt}" src="/video/blog/{nom}.mp4" aria-label="{e(titol)}"></video>
    </section>"""
        ld.append({"@context": "https://schema.org", "@type": "VideoObject", "name": f"{p['h1']}: {titol}", "description": text,
                   "thumbnailUrl": f"{DOMINI}/video/blog/{nom}.webp", "contentUrl": f"{DOMINI}/video/blog/{nom}.mp4",
                   "uploadDate": entrada["data"] + "T12:00:00+01:00", "duration": f"PT{segons}S", "inLanguage": "es"})
    nota = f'<p class="note">{e(p["nota"])}</p>' if p["nota"] else ""
    cos = f"""{CSS}
    <div class="entrada">
      <h1>{e(p["h1"])}</h1>
      <p class="note"><a href="{INDEX[lang]["url"]}">Blog</a> · <time datetime="{entrada["data"]}">{data_text(entrada["data"], lang)}</time></p>
      <p class="lead">{e(p["intro"])}</p>
      {nota}{passos}
    </div>
  </div>
  <section class="dark"><div class="wrap grid2">
    <div><h2>{e(p["ctaTitle"])}</h2><p>{e(p["cta"])}</p></div>
    {on_som(p, wa)}
  </div></section>
  <script type="application/ld+json">{json.dumps(ld, ensure_ascii=False, separators=(",", ":"))}</script>"""
    return marc(lang, p, pagines, T[lang], cos)


def pagina_index(lang, T):
    pagines = {l: {**DOMICILI[l], **INDEX[l]} for l in INICI}
    p = pagines[lang]
    targetes = "".join(
        f'<a class="targeta" href="{n[lang]["url"]}"><img src="/video/blog/{n["portada"]}.webp" alt="" loading="lazy">'
        f'<div><time class="note" datetime="{n["data"]}">{data_text(n["data"], lang)}</time><h2>{e(n[lang]["h1"])}</h2>'
        f'<span>{e(p["llegir"])}</span></div></a>'
        for n in sorted(ENTRADES, key=lambda n: n["data"], reverse=True))
    cos = f"""{CSS}
    <h1 style="margin-top:28px">{e(p["h1"])}</h1>
    <p class="lead">{e(p["intro"])}</p>
    <div class="targetes">{targetes}</div>
  </div>"""
    return marc(lang, p, pagines, T[lang], cos)


def genera(T):
    sortida, grups = {}, [[(l, INDEX[l]["url"]) for l in INICI]]
    for l in INICI:
        sortida[INDEX[l]["url"].strip("/") + "/index.html"] = pagina_index(l, T)
    for n in ENTRADES:
        for l in INICI:
            sortida[n[l]["url"].strip("/") + "/index.html"] = pagina_entrada(n, l, T)
        grups.append([(l, n[l]["url"]) for l in INICI])
    return sortida, grups
