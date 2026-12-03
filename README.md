# ARVIA — Nacidos para explorar

Sitio estático (HTML/CSS/JS, sin dependencias) para vender canopys, canopers y racks de caja de acero. Idioma: español rioplatense (es-AR).

## Estructura
- `products.py` — **todo el contenido** (productos, textos, modelos compatibles, número de WhatsApp).
- `build.py` — genera `index.html` y `productos/*.html` desde `products.py`.
- `css/style.css`, `js/main.js` — estilos y comportamiento.
- `assets/brand/` — logo (versiones oscura/clara, transparentes). `assets/img/` — fotos de producto.

## Uso
```
python3 build.py          # regenera las páginas
python3 -m http.server    # previsualizar en http://localhost:8000
```

## Pendientes
- Cargar el número real de WhatsApp en `products.py` (`WHATSAPP`).
- Reemplazar las fotos provisorias (tomadas del catálogo de Tendaro, algunas con su marca) por fotos propias.
- Agregar precios, plazos de entrega a Argentina, garantía y datos de contacto reales.

## Fotos de modelos
Las fotos de la sección "Compatibilidad" son de Wikimedia Commons (licencias CC). Los créditos están en `MODEL_PHOTOS` (products.py) y se muestran en el sitio. Reemplazalas por fotos propias cuando las tengas.
