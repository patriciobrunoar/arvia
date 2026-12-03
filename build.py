#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera el sitio estático de ARVIA a partir de products.py.

Uso:  python3 build.py
Salida: index.html y productos/<slug>.html en la raíz del repo.
"""
import hashlib
import html
import json
import os
import re
from urllib.parse import quote

from products import (MODEL_PHOTOS, PRODUCTS, SITE_NAME, STEPS, TAGLINE, WHATSAPP, WHY)

ROOT = os.path.dirname(os.path.abspath(__file__))
e = html.escape


def _ver(rel):
    """Hash corto del archivo, para que el navegador no use una copia vieja en caché."""
    with open(os.path.join(ROOT, rel), "rb") as f:
        return hashlib.md5(f.read()).hexdigest()[:8]


CSS_V = _ver("css/style.css")
JS_V = _ver("js/main.js")

WA_ICON = ('<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 0 0 4.74 1.21h.01c5.46 0 9.91-4.45 9.91-9.91A9.85 9.85 0 0 0 12.04 2Zm0 18.15a8.2 8.2 0 0 1-4.19-1.15l-.3-.18-3.12.82.83-3.04-.2-.31a8.2 8.2 0 0 1-1.26-4.38c0-4.54 3.7-8.24 8.25-8.24a8.2 8.2 0 0 1 8.23 8.25c0 4.54-3.7 8.23-8.24 8.23Zm4.52-6.16c-.25-.12-1.47-.72-1.69-.81-.23-.08-.39-.12-.56.13-.16.25-.64.81-.78.97-.14.17-.29.19-.54.06-.25-.12-1.05-.39-2-1.23-.74-.66-1.23-1.47-1.38-1.72-.14-.25-.02-.38.11-.5.11-.11.25-.29.37-.43.12-.15.16-.25.25-.41.08-.17.04-.31-.02-.43-.06-.12-.56-1.34-.76-1.84-.2-.48-.41-.42-.56-.42h-.48c-.17 0-.43.06-.66.31-.22.25-.86.85-.86 2.07 0 1.22.89 2.4 1.01 2.56.12.17 1.75 2.67 4.23 3.74.59.26 1.05.41 1.41.52.59.19 1.13.16 1.56.1.48-.07 1.47-.6 1.67-1.18.21-.58.21-1.07.14-1.18-.06-.1-.23-.16-.48-.29Z"/></svg>')

MENU_ICON = ('<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true">'
             '<path d="M4 7h16M4 12h16M4 17h16"/></svg>')

# Íconos de línea (24x24) para "Por qué Arvia"; pathLength=1 permite animar el trazo.
_S = 'viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"'
WHY_ICONS = [
    # escudo con tilde: acero galvanizado
    f'<svg {_S}><path pathLength="1" d="M12 3l7.5 3v5.5c0 4.6-3.1 8.3-7.5 9.9-4.4-1.6-7.5-5.3-7.5-9.9V6L12 3z"/><path pathLength="1" d="M8.6 12.2l2.3 2.3 4.5-4.7"/></svg>',
    # pick-up: a medida de tu pick-up
    f'<svg {_S}><path pathLength="1" d="M2.5 16.5v-3.4l2.6-.9 1.7-3.7h6.1l1.9 3.6h4.7l2 1.4v3"/><path pathLength="1" d="M2.5 16.5h2.1M9.4 16.5h5.2M19.4 16.5h2.1"/><circle pathLength="1" cx="7" cy="17" r="2.4"/><circle pathLength="1" cx="17" cy="17" r="2.4"/></svg>',
    # llave: instalación simple
    f'<svg {_S}><path pathLength="1" d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9l-3.8 3.8z"/></svg>',
    # brújula: listo para la aventura
    f'<svg {_S}><circle pathLength="1" cx="12" cy="12" r="9.5"/><path pathLength="1" d="M16.2 7.8l-2.1 6.3-6.3 2.1 2.1-6.3z"/></svg>',
]


def wa_link(text):
    return f"https://wa.me/{WHATSAPP}?text={quote(text)}"


def page(*, title, desc, body, root="", og_image="assets/img/canopy-g73.jpg", jsonld=None, current="", wa_msg="Hola! Quiero consultar por los productos de Arvia."):
    nav_items = [
        ("productos", f"{root}index.html#productos", "Productos"),
        ("porque", f"{root}index.html#por-que-arvia", "Por qué Arvia"),
        ("compat", f"{root}index.html#compatibilidad", "Compatibilidad"),
        ("contacto", f"{root}index.html#contacto", "Contacto"),
    ]
    nav = "\n".join(
        f'        <a href="{href}"{" aria-current=\"page\"" if key == current else ""}>{label}</a>'
        for key, href, label in nav_items
    )
    ld = f'\n  <script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>' if jsonld else ""
    return f"""<!doctype html>
<html lang="es-AR">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}">
  <meta name="theme-color" content="#fbf6f3">
  <meta property="og:type" content="website">
  <meta property="og:locale" content="es_AR">
  <meta property="og:site_name" content="{SITE_NAME}">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:image" content="{root}{og_image}">
  <link rel="icon" type="image/png" href="{root}assets/brand/favicon.png">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Jost:wght@400;500;600&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="{root}css/style.css?v={CSS_V}">{ld}
</head>
<body>
  <div class="progress" aria-hidden="true"></div>
  <a class="sr-only" href="#contenido">Saltar al contenido</a>
  <header class="site-header">
    <div class="container header-inner">
      <a class="brand" href="{root}index.html" aria-label="{SITE_NAME} — inicio">
        <img class="brand-mark" src="{root}assets/brand/logo-mark.png" alt="" width="56" height="38">
        <img class="brand-word" src="{root}assets/brand/logo-wordmark.png" alt="{SITE_NAME}" width="122" height="20">
      </a>
      <button class="nav-toggle" aria-expanded="false" aria-controls="nav" aria-label="Abrir menú">{MENU_ICON}</button>
      <nav class="nav" id="nav" aria-label="Principal">
{nav}
        <a class="btn btn--primary btn--sm" href="{wa_link('Hola! Quiero consultar por los productos de Arvia.')}" target="_blank" rel="noopener">{WA_ICON} WhatsApp</a>
      </nav>
    </div>
  </header>
  <main id="contenido">
{body}
  </main>
  <footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-brand">
          <img class="mark" src="{root}assets/brand/logo-mark-light.png" alt="" width="94" height="64">
          <img class="word" src="{root}assets/brand/logo-wordmark-light.png" alt="{SITE_NAME}" width="158" height="26">
          <p>{TAGLINE}</p>
        </div>
        <div>
          <h4>Productos</h4>
          <ul>
{chr(10).join(f'            <li><a href="{root}productos/{p["slug"]}.html">{e(p["short_name"])}</a></li>' for p in PRODUCTS)}
          </ul>
        </div>
        <div>
          <h4>Contacto</h4>
          <ul>
            <li><a href="{wa_link('Hola! Quiero consultar por los productos de Arvia.')}" target="_blank" rel="noopener">WhatsApp</a></li>
            <li><a href="{root}index.html#compatibilidad">Compatibilidad</a></li>
            <li><a href="{root}index.html#contacto">Pedir presupuesto</a></li>
          </ul>
        </div>
      </div>
      <div class="footer-bottom">
        <span>© <span data-year>2026</span> {SITE_NAME}. Todos los derechos reservados.</span>
        <span>Nacidos para explorar.</span>
      </div>
    </div>
  </footer>
  <a class="wa-float" href="{wa_link(wa_msg)}" target="_blank" rel="noopener" aria-label="Escribinos por WhatsApp">
    {WA_ICON}<span class="wa-label">Escribinos</span>
  </a>
  <script>window.ARVIA_WA = "{WHATSAPP}";</script>
  <script src="{root}js/main.js?v={JS_V}" defer></script>
</body>
</html>
"""


def nb(s):
    """Escapa y evita que 'pick-up(s)' se corte en el guion al saltar de línea."""
    return e(s).replace("pick-up", '<span class="nw">pick-up</span>')


def version_html(v):
    """'Cabina doble 1995–2012 · en desarrollo' -> etiqueta + años en líneas separadas (sin cortar el rango de años)."""
    base = v.split(" · ")[0]
    mt = re.search(r"(\d{4}–\d{4})$", base)
    if not mt:
        return f"<span>{e(base)}</span>"
    label = base[: mt.start()].strip()
    return (f"<span>{e(label)}</span>" if label else "") + f'<span class="yrs">{e(mt.group(1))}</span>'


def card(p, root="", i=0):
    return f"""        <a class="card reveal" style="--d:{i * 0.09:.2f}s" href="{root}productos/{p['slug']}.html">
          <div class="card-img">
            <img src="{root}assets/img/{p['image']}" alt="{e(p['gallery'][0][1])}" loading="lazy" width="800" height="600">
            <span class="tag">{e(p['badge'])}</span>
          </div>
          <div class="card-body">
            <span class="card-cat">{e(p['category'])}</span>
            <h3>{nb(p['name'])}</h3>
            <p>{e(p['card_text'])}</p>
            <span class="card-link">Ver detalle</span>
          </div>
        </a>"""


def build_home():
    canopy = PRODUCTS[0]
    cards = "\n".join(card(p, "", i) for i, p in enumerate(PRODUCTS))
    why = "\n".join(
        f'        <div class="feature reveal" style="--d:{(i - 1) * 0.1:.1f}s"><span class="icon">{WHY_ICONS[i - 1]}</span><span class="num">0{i}</span><h3>{e(t)}</h3><p>{e(d)}</p></div>'
        for i, (t, d) in enumerate(WHY, 1)
    )
    steps = "\n".join(
        f'        <li class="reveal" style="--d:{i * 0.1:.1f}s"><h3>{e(t)}</h3><p>{e(d)}</p></li>' for i, (t, d) in enumerate(STEPS)
    )
    model_cards = "\n".join(
        f'''        <figure class="model reveal" style="--d:{(i % 3) * 0.08:.2f}s">
          <div class="model-img"><img src="assets/img/models/{img}" alt="{e(m)} {e(v.split(" · ")[0])} (foto de referencia)" loading="lazy" width="900" height="600"></div>
          <figcaption><strong>{e(m)}</strong>{version_html(v)}{"<em class=pill>" + e(v.split(" · ")[1]) + "</em>" if " · " in v else ""}</figcaption>
        </figure>'''
        for i, (m, v, img) in enumerate(canopy["models"])
    )
    credits = "\n".join(
        f'''          <li>{e(a.replace("&", "y"))} — <a href="https://commons.wikimedia.org/wiki/File:{quote(t.replace(" ", "_"))}" target="_blank" rel="noopener">{e(t)}</a> · {e(l)}</li>'''
        for f, (t, a, l) in MODEL_PHOTOS.items()
    )
    options = "\n".join(f'          <option>{e(p["name"])}</option>' for p in PRODUCTS)
    body = f"""
    <section class="hero">
      <div class="hero-media" data-parallax="0.22"><img src="assets/img/canopy-g72.jpg" alt="Pick-up con canopy de acero con las puertas laterales abiertas" fetchpriority="high"></div>
      <div class="hero-glow" aria-hidden="true"></div>
      <div class="container hero-inner" data-hero-content>
        <span class="eyebrow fx" style="--d:.15s">Canopys · Campers · Racks</span>
        <h1 aria-label="Nacidos para explorar">
          <span class="line" aria-hidden="true"><span style="--d:.3s">Nacidos para</span></span>
          <span class="line" aria-hidden="true"><span style="--d:.45s"><em>explorar</em></span></span>
        </h1>
        <p class="lead fx" style="--d:.7s">Canopys, cúpulas y racks de acero para tu pick-up. Más espacio, más protección y más aventura en cada viaje.</p>
        <div class="hero-actions fx" style="--d:.9s">
          <a class="btn btn--primary" href="#productos">Ver productos</a>
          <a class="btn btn--ghost btn--light" href="#contacto">Pedir presupuesto</a>
        </div>
      </div>
      <a class="scroll-cue" href="#productos" aria-label="Ir a los productos"><span></span></a>
      <div class="hero-strip"><ul>
        <li>Acero galvanizado</li><li>Diseñado por modelo</li><li>Instalación simple</li><li>Listo para la ruta</li>
      </ul></div>
    </section>

    <div class="marquee" aria-hidden="true">
      <div class="marquee-track">
        <span>Nacidos para explorar</span><i>◆</i><span class="o">Canopys</span><i>◆</i><span>Campers</span><i>◆</i><span class="o">Racks de caja</span><i>◆</i>
        <span>Nacidos para explorar</span><i>◆</i><span class="o">Canopys</span><i>◆</i><span>Campers</span><i>◆</i><span class="o">Racks de caja</span><i>◆</i>
      </div>
    </div>

    <section class="section section--topo" id="productos">
      <div class="container">
        <div class="section-head">
          <span class="eyebrow">Catálogo</span>
          <h2>Equipá tu pick-up para la ruta</h2>
          <p>Canopys, canopers y racks de caja: fabricados en acero, pensados para viajar y acampar.</p>
        </div>
        <div class="product-grid">
{cards}
        </div>
      </div>
    </section>

    <section class="stats">
      <div class="container stats-grid">
        <div class="stat reveal"><b data-count="9">9</b><span>modelos de pick-up con canopy</span></div>
        <div class="stat reveal" style="--d:.1s"><b data-count="150" data-suffix=" kg">150 kg</b><span>de carga dinámica en el rack alto</span></div>
        <div class="stat reveal" style="--d:.2s"><b data-count="360" data-suffix=" kg">360 kg</b><span>de carga estática en el rack alto</span></div>
        <div class="stat reveal" style="--d:.3s"><b data-count="3">3</b><span>puertas de acceso en el Canoper 160</span></div>
      </div>
    </section>

    <section class="section section--dark section--topo-light" id="por-que-arvia">
      <img class="watermark" src="assets/brand/logo-mark-light.png" alt="" aria-hidden="true" data-parallax="-0.12" width="543" height="368">
      <div class="container">
        <div class="section-head">
          <span class="eyebrow">Por qué Arvia</span>
          <h2>Construido para resistir. Diseñado para viajar.</h2>
          <p>Equipamiento de acero para pick-ups: piezas robustas, bien terminadas y pensadas para cada modelo.</p>
        </div>
        <div class="features">
{why}
        </div>
      </div>
    </section>

    <section class="band" aria-label="Arvia">
      <div class="band-media" data-parallax="0.18"><img src="assets/img/canoper-5.jpg" alt="Pick-up blanca con Canoper instalado frente a un galpón" loading="lazy"></div>
      <div class="container band-inner">
        <span class="eyebrow">Arvia</span>
        <h2 class="reveal">Donde termina el asfalto, <em>empieza la aventura.</em></h2>
      </div>
    </section>

    <section class="section" id="compatibilidad">
      <div class="container">
        <div class="section-head">
          <span class="eyebrow">Compatibilidad</span>
          <h2>Un canopy para tu modelo</h2>
          <p>Cada canopy está diseñado para un modelo de pick-up en particular. Estos son los modelos disponibles hoy.</p>
        </div>
        <div class="models-grid">
{model_cards}
        </div>
        <p class="note">¿No ves tu pick-up? Consultanos: sumamos modelos según la demanda. Confirmamos la compatibilidad con tu versión antes de que compres. Las fotos son de referencia y pueden no coincidir exactamente con el año o la versión.</p>
        <details class="credits">
          <summary>Créditos de las fotos</summary>
          <ul>
{credits}
          </ul>
          <p>Fotos de Wikimedia Commons, usadas bajo sus licencias Creative Commons. Fueron recortadas y recoloreadas en el cobre de Arvia.</p>
        </details>
      </div>
    </section>

    <section class="section section--soft section--topo" id="como-comprar">
      <div class="container">
        <div class="section-head">
          <span class="eyebrow">Cómo comprar</span>
          <h2>De tu consulta a la ruta</h2>
        </div>
        <ol class="steps">
{steps}
        </ol>
      </div>
    </section>

    <section class="section" id="contacto">
      <div class="container contact">
        <div>
          <span class="eyebrow">Contacto</span>
          <h2 style="font-size:clamp(1.9rem,4vw,2.9rem)">Contanos qué necesitás</h2>
          <p style="color:var(--ink-soft)">Completá los datos de tu pick-up y te respondemos por WhatsApp con la información y el presupuesto.</p>
          <p><a class="btn btn--primary" href="{wa_link('Hola! Quiero consultar por los productos de Arvia.')}" target="_blank" rel="noopener">{WA_ICON} Escribinos por WhatsApp</a></p>
        </div>
        <form class="form" id="consulta" novalidate>
          <label>Producto
            <select name="producto">
              <option value="">Quiero asesoramiento</option>
{options}
            </select>
          </label>
          <div class="row">
            <label>Marca y modelo
              <input name="modelo" type="text" placeholder="Ej.: Toyota Hilux" autocomplete="off">
            </label>
            <label>Año / versión
              <input name="anio" type="text" placeholder="Ej.: 2018 cabina doble" autocomplete="off">
            </label>
          </div>
          <label>Nombre
            <input name="nombre" type="text" autocomplete="name">
          </label>
          <label>Mensaje
            <textarea name="mensaje" placeholder="Contanos cómo pensás usarlo…"></textarea>
          </label>
          <button class="btn btn--primary" type="submit">{WA_ICON} Enviar por WhatsApp</button>
          <small>Se abre WhatsApp con tu consulta ya armada.</small>
        </form>
      </div>
    </section>
"""
    return page(
        title="ARVIA — Nacidos para explorar | Canopys, cúpulas y racks para pick-ups",
        desc="Canopys, cúpulas, canopers y racks de caja de acero para pick-ups. Para Hilux, Ranger, S10, Frontier y Fiat Toro.",
        body=body,
        og_image="assets/img/canopy-g72.jpg",
    )


def build_product(p):
    root = "../"
    gallery = p["gallery"]
    thumbs = "\n".join(
        f'          <button class="thumb" type="button" data-src="{root}assets/img/{src}" data-alt="{e(alt)}" aria-label="{e(alt)}"{" aria-current=\"true\"" if i == 0 else ""}>'
        f'<img src="{root}assets/img/{src}" alt="" loading="lazy" width="160" height="160"></button>'
        for i, (src, alt) in enumerate(gallery)
    )
    li = lambda items: "\n".join(f"            <li>{e(x)}</li>" for x in items)
    specs = "\n".join(f"            <tr><th>{e(k)}</th><td>{e(v)}</td></tr>" for k, v in p["specs"])
    options = ""
    if p["options"]:
        options = f"""
        <div class="pdp-block">
          <h2>{e(p['options_title'])}</h2>
          <ul class="ticks">
{li(p['options'])}
          </ul>
        </div>"""
    models = ""
    if p["models"]:
        items = "\n".join(
            f"            <li><strong>{e(m)}</strong> <small>{e(v)}</small></li>" for m, v, _img in p["models"]
        )
        models = f"""
        <div class="pdp-block">
          <h2>Vehículos disponibles</h2>
          <ul class="ticks models">
{items}
          </ul>
          <p class="note">Consultanos por la compatibilidad con tu versión exacta antes de pedir.</p>
        </div>"""
    extra = f"<p>{e(p['extra'])}</p>" if p.get("extra") else ""
    related = [q for q in PRODUCTS if q["slug"] != p["slug"]]
    rel_cards = "\n".join(card(q, root, i) for i, q in enumerate(related))
    msg = f"Hola! Quiero consultar por el producto «{p['name']}» de Arvia."
    jsonld = {
        "@context": "https://schema.org",
        "@type": "Product",
        "name": p["name"],
        "description": p["intro"],
        "image": [f"assets/img/{s}" for s, _ in gallery[:3]],
        "brand": {"@type": "Brand", "name": SITE_NAME},
        "category": p["category"],
    }
    body = f"""
    <div class="container">
      <nav class="crumbs" aria-label="Migas de pan">
        <a href="{root}index.html">Inicio</a><span aria-hidden="true">/</span><a href="{root}index.html#productos">Productos</a><span aria-hidden="true">/</span>{e(p['short_name'])}
      </nav>
      <div class="pdp">
        <div class="gallery">
          <div class="gallery-main"><img id="gallery-main" src="{root}assets/img/{gallery[0][0]}" alt="{e(gallery[0][1])}" width="1200" height="900"></div>
          <div class="thumbs" role="group" aria-label="Galería de fotos">
{thumbs}
          </div>
        </div>
        <div class="pdp-info">
          <span class="eyebrow">{e(p['category'])}</span>
          <h1>{nb(p['name'])}</h1>
          <p class="sub">{e(p['sub'])}</p>
          <div class="badges"><span class="pill">{e(p['badge'])}</span></div>
          <p>{e(p['intro'])}</p>
          {extra}
          <p class="note"><strong>{e(p['note'])}</strong></p>
          <div class="pdp-cta">
            <a class="btn btn--primary" href="{wa_link(msg)}" target="_blank" rel="noopener">{WA_ICON} Consultar precio y plazo</a>
            <a class="btn btn--ghost" href="{root}index.html#contacto">Pedir presupuesto</a>
          </div>

          <div class="pdp-block">
            <h2>A quién se destina</h2>
            <ul class="ticks">
{li(p['audience'])}
            </ul>
          </div>
          <div class="pdp-block">
            <h2>Características</h2>
            <ul class="ticks">
{li(p['features'])}
            </ul>
          </div>
          <div class="pdp-block">
            <h2>Especificaciones</h2>
            <table class="spec">
{specs}
            </table>
          </div>{options}{models}
        </div>
      </div>
    </div>

    <section class="section related">
      <div class="container">
        <div class="section-head"><span class="eyebrow">Seguí explorando</span><h2>Otros productos</h2></div>
        <div class="product-grid">
{rel_cards}
        </div>
      </div>
    </section>
"""
    return page(
        title=f"{p['name']} | {SITE_NAME}",
        desc=f"{p['sub']} {p['card_text']}",
        body=body,
        root=root,
        og_image=f"assets/img/{p['image']}",
        jsonld=jsonld,
        current="productos",
        wa_msg=msg,
    )


def write(path, content):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    print("escrito", path)


if __name__ == "__main__":
    write("index.html", build_home())
    for p in PRODUCTS:
        write(f"productos/{p['slug']}.html", build_product(p))
