# -*- coding: utf-8 -*-
"""Contenido del sitio de ARVIA (español rioplatense).

Para agregar o editar productos, modificá esta lista y corré `python3 build.py`.
Fuente de la información inicial: catálogo de Tendaro, traducido y adaptado.
"""

# TODO: reemplazar por el número real (formato internacional, sin + ni espacios).
# Ejemplo Argentina celular: 54911XXXXXXXX
WHATSAPP = "5491100000000"
WHATSAPP_PLACEHOLDER = True  # poné False cuando cargues el número real

SITE_NAME = "ARVIA"
TAGLINE = "Nacidos para explorar"

PRODUCTS = [
    {
        "slug": "canopy-para-pickups",
        "name": "Canopy de acero para pick-ups",
        "short_name": "Canopy",
        "category": "Canopys y cúpulas",
        "badge": "Disponible",
        "card_text": "Cúpula de acero y aluminio, de bajo peso, con proyecto individual para cada modelo de pick-up.",
        "sub": "Cúpula de acero y aluminio, diseñada a medida para tu pick-up.",
        "intro": (
            "Un proyecto individual para cada modelo de camioneta: acero y aluminio, bajo peso y "
            "puertas laterales altas para acceder cómodo a todo el interior de la caja. "
            "Ganás un espacio cubierto para proteger el equipaje y darle versatilidad a la caja."
        ),
        "note": "Consultanos disponibilidad y modelos. Confirmamos la compatibilidad con tu pick-up.",
        "image": "canopy-g73.jpg",
        "gallery": [
            ("canopy-g73.jpg", "Canopy de acero color arena con las puertas laterales abiertas"),
            ("canopy-g55.jpg", "Vista trasera del canopy instalado sobre una pick-up blanca"),
            ("canopy-g72.jpg", "Puertas laterales altas abiertas con organizador interno"),
            ("canopy-g56.jpg", "Canopy de acero, vista trasera tres cuartos"),
            ("canopy-0.jpg", "Canopy negro con panel lateral perforado en Toyota Hilux"),
            ("canopy-4.jpg", "Canopy con puerta trasera levantada en Hilux cabina doble"),
            ("canopy-7.jpg", "Canopy con ambas puertas laterales abiertas"),
            ("canopy-2.jpg", "Detalle del panel lateral perforado del canopy"),
            ("canopy-1.jpg", "Canopy con ventana lateral de policarbonato"),
        ],
        "audience": [
            "Pick-ups medianas",
            "Quienes necesitan un espacio cubierto en la caja de la camioneta",
            "Viajeros que buscan versatilidad en el uso de la caja, con protección para el equipaje",
        ],
        "features": [
            "Fabricación en acero y aluminio",
            "Bajo peso",
            "Puertas laterales altas que facilitan el acceso al interior de la caja",
            "Fácil instalación",
            "Proyecto individual para cada modelo de pick-up",
        ],
        "specs": [
            ("Altura", "550 mm o 650 mm (a elección del cliente)"),
            ("Largo y ancho", "Variables según el modelo de pick-up"),
            ("Materiales", "Acero y aluminio"),
            ("Diseño", "Proyecto individual por modelo de pick-up"),
        ],
        "options_title": "Opcionales",
        "options": [
            "Policarbonato entre la cabina y el canopy",
            "Muebles y slide interno",
            "Armario lateral de acero",
            "Sistema de resortes en las puertas",
            "División interna de 2 niveles",
        ],
        "models": [
            ("Ford Ranger", "Cabina doble 1995–2012", "ranger-1995-2012.webp"),
            ("Ford Ranger", "Cabina doble 2013–2024", "ranger-2013-2024.webp"),
            ("Toyota Hilux", "Cabina doble 2015–2025", "hilux-2015-2025.webp"),
            ("Toyota Hilux", "Cabina doble 2005–2014", "hilux-2005-2014.webp"),
            ("Toyota Hilux", "Cabina doble 1994–2004", "hilux-1994-2004.webp"),
            ("Chevrolet S10", "Cabina extendida 1995–2012", "s10-1995-2012.webp"),
            ("Chevrolet S10", "Cabina doble 2013–2025", "s10-2013-2025.webp"),
            ("Nissan Frontier", "2008–2015", "frontier-2008-2015.webp"),
            ("Mitsubishi L200 Triton", "2022–2024 · en desarrollo", "triton-2022-2024.webp"),
        ],
    },
    {
        "slug": "canoper-160",
        "name": "Canoper 160",
        "short_name": "Canoper 160",
        "category": "Canopers · Campers",
        "badge": "Disponible",
        "card_text": "Canopy y camper en un solo equipo: estructura rígida de acero para la caja de tu pick-up.",
        "sub": "Canopy y camper en un solo equipo: tu pick-up lista para acampar.",
        "intro": (
            "El Canoper 160 combina la protección de un canopy con un módulo camper rígido que se "
            "monta sobre la caja. Estructura de acero galvanizado, tres puertas de acceso y cierres "
            "herméticos para viajar liviano y acampar donde quieras."
        ),
        "note": "Consultanos disponibilidad, plazos de entrega y formas de pago.",
        "image": "canoper-1.jpg",
        "gallery": [
            ("canoper-1.jpg", "Canoper 160 desplegado sobre una pick-up blanca"),
            ("canoper-4.jpg", "Canoper 160 visto desde atrás con puerta trasera abierta"),
            ("canoper-5.jpg", "Canoper 160 instalado en una pick-up mediana"),
            ("canoper-3.jpg", "Ingreso al camper desde el interior de la caja"),
            ("canoper-6.jpg", "Detalle de las puertas y los cierres del Canoper"),
            ("canoper-2.jpg", "Interior acolchado del camper"),
        ],
        "audience": [
            "Pick-ups medianas",
            "Quienes necesitan un espacio cubierto en la caja",
            "Viajeros que buscan versatilidad en el uso de la caja",
        ],
        "features": [
            "Fabricación en acero 1020 galvanizado",
            "Puertas laterales altas que facilitan el acceso al interior de la caja",
            "Fácil instalación",
            "Ingreso al módulo camper por dentro de la caja o por el lado exterior",
            "Fijación en los puntos originales de la camioneta",
        ],
        "specs": [
            ("Peso", "330 kg"),
            ("Altura total (cerrado)", "1350 mm desde la base de la caja"),
            ("Tamaño total del módulo", "240 × 160 cm"),
            ("Puertas", "3: dos laterales tipo ala de gaviota y una trasera con apertura lateral"),
            ("Cierres", "Herméticos"),
            ("Material", "Acero 1020 galvanizado"),
        ],
        "options_title": None,
        "options": [],
        "models": [],
    },
    {
        "slug": "rack-de-caja-fiat-toro",
        "name": "Rack de caja para Fiat Toro",
        "short_name": "Rack Fiat Toro",
        "category": "Racks de caja",
        "badge": "Para Fiat Toro",
        "card_text": "Rack de acero galvanizado hecho a medida para la Fiat Toro, ideal para viajar y transportar equipo.",
        "sub": "Robusto, galvanizado y hecho a medida para tu Fiat Toro.",
        "intro": (
            "El rack de caja para Fiat Toro es el accesorio ideal para quien busca practicidad, "
            "robustez y versatilidad, en el día a día o en la ruta. Producido en acero carbono "
            "galvanizado con pintura electrostática y montaje reforzado: alta resistencia, "
            "durabilidad y protección contra la oxidación."
        ),
        "extra": (
            "Hecho a medida para el modelo, se adapta a la caja de la Toro y ofrece seguridad en el "
            "transporte de distintas cargas. Sirve para ampliar la "
            "capacidad de carga o usarlo como portaequipajes para equipos de camping y materiales de trabajo."
        ),
        "note": "Consultanos disponibilidad. Es una pieza específica para la Fiat Toro.",
        "image": "toro-3.jpg",
        "gallery": [
            ("toro-3.jpg", "Detalle del rack de caja instalado en una Fiat Toro"),
            ("toro-4.jpg", "Estructura del rack con el logo Toro grabado"),
            ("toro-1.jpg", "Rack de caja instalado, vista trasera"),
            ("toro-2.jpg", "Render 3D de la estructura del rack"),
        ],
        "audience": [
            "Propietarios de Fiat Toro",
            "Quienes necesitan un portaequipajes sólido en la caja",
            "Quienes necesitan ampliar la capacidad de carga para camping o trabajo",
        ],
        "features": [
            "Fabricado en acero carbono galvanizado",
            "Montaje robusto",
            "Tornillos de acero inoxidable",
            "Pintura electrostática",
            "Desarrollado para el transporte de equipos y cargas",
            "Hecho a medida para la Fiat Toro",
        ],
        "specs": [
            ("Compatibilidad", "Fiat Toro"),
            ("Material", "Acero carbono galvanizado"),
            ("Terminación", "Pintura electrostática"),
            ("Tornillería", "Acero inoxidable"),
            ("Uso", "Camping, viajes y carga general"),
        ],
        "options_title": None,
        "options": [],
        "models": [],
    },
    {
        "slug": "rack-de-caja-pickups-medianas",
        "name": "Rack de caja alto para pick-ups medianas",
        "short_name": "Rack pick-ups medianas",
        "category": "Racks de caja",
        "badge": "Pick-ups medianas",
        "card_text": "Rack alto de acero galvanizado con capacidad de 150 kg dinámicos y 360 kg estáticos.",
        "sub": "Rack robusto y fácil de instalar para tu pick-up.",
        "intro": (
            "Rack de caja alto para pick-ups medianas con carrocería sobre chasis. Un sistema de "
            "encastres, cerchas y barras de refuerzo ayuda a distribuir mejor el peso. "
            "Pensado para quienes necesitan una estructura robusta y fácil de instalar."
        ),
        "note": "Consultanos disponibilidad, plazos de entrega y formas de pago.",
        "image": "medias-4.jpg",
        "gallery": [
            ("medias-4.jpg", "Detalle del panel perforado con el logo grabado"),
            ("medias-3.jpg", "Rack de caja alto instalado en una pick-up blanca, vista interior"),
            ("medias-2.jpg", "Rack de caja con paneles perforados, vista lateral"),
        ],
        "audience": [
            "Pick-ups medianas con carrocería sobre chasis",
            "Quienes necesitan un rack robusto y fácil de instalar",
            "Quienes viajan y necesitan más capacidad de carga",
        ],
        "features": [
            "Fabricación en acero carbono galvanizado con pintura electrostática",
            "Sistema de encastres, cerchas y barras de refuerzo para distribuir mejor el peso",
            "Pensado para viajes y transporte de equipos",
        ],
        "specs": [
            ("Capacidad dinámica", "150 kg"),
            ("Capacidad estática", "360 kg"),
            ("Altura", "mínima 47 mm · máxima 65 mm"),
            ("Ancho", "mínimo 1400 mm · máximo 1700 mm"),
            ("Largo interno", "1000 mm"),
            ("Material", "Acero carbono galvanizado"),
            ("Terminación", "Pintura electrostática"),
        ],
        "options_title": None,
        "options": [],
        "models": [],
    },
]

WHY = [
    ("Acero galvanizado", "Estructuras de acero con tratamiento galvanizado y pintura electrostática, pensadas para durar y resistir la oxidación."),
    ("A medida de tu pick-up", "Piezas diseñadas por modelo de pick-up para que encastren como corresponde."),
    ("Instalación simple", "Fijación en los puntos originales de la camioneta, sin vueltas."),
    ("Listo para la aventura", "Canopys, campers y racks que trabajan juntos: más espacio, más protección, más kilómetros."),
]

STEPS = [
    ("Elegí tu equipo", "Mirá los productos y quedate con el que mejor se adapte a tu forma de viajar."),
    ("Consultanos", "Contanos marca, modelo y año de tu pick-up para confirmar la compatibilidad."),
    ("Confirmamos", "Te confirmamos disponibilidad, precio, plazos y forma de entrega."),
    ("A explorar", "Instalalo, cargá el equipo y salí a la ruta."),
]


# Fotos de referencia de los modelos (Wikimedia Commons). Archivo -> (página en Commons, autor, licencia).
# Son fotos ilustrativas (recortadas y recoloreadas con el cobre de la marca): pueden no coincidir exactamente con año/versión.
MODEL_PHOTOS = {
    "ranger-1995-2012.webp": ("Ford Ranger Heritage 2.3 XLT 2010 (14790098415).jpg", "order_242 (Chile)", "CC BY-SA 2.0"),
    "ranger-2013-2024.webp": ("2015 Ford Ranger XLT Double Cab (New Zealand).jpg", "NZ Car Freak", "CC BY-SA 4.0"),
    "hilux-2015-2025.webp": ("2020 Toyota Hilux Revo 4x4 Double-Cab 2.8 Rocco.jpg", "Chanokchon", "CC BY-SA 4.0"),
    "hilux-2005-2014.webp": ("Toyota Hilux Double Cab 3.0 D-4D front.jpg", "M 93", "CC BY-SA 3.0"),
    "hilux-1994-2004.webp": ("Toyota Hilux 2.4 D double cab (DZRH fleet media truck) 2000.jpg", "Ethan Llamas", "CC BY-SA 4.0"),
    "s10-1995-2012.webp": ("98-04 Chevrolet S-10.jpg", "IFCAR", "Dominio público"),
    "s10-2013-2025.webp": ("2024 Chevrolet S-10 2.8 CTDI LTZ 4x4 (second facelift).jpg", "Just a Man", "CC BY 4.0"),
    "frontier-2008-2015.webp": ("2007 Nissan Navara 2.5 DCI Double Cab 4 WD (8098050618).jpg", "free photos & art", "CC BY 2.0"),
    "triton-2022-2024.webp": ("Mitsubishi Triton Double Cab GSR '24 (1).jpg", "Oq10pass", "CC0"),
}
