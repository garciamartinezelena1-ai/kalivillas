#!/usr/bin/env python3
"""Genera las páginas estáticas e indexables de Kali Villas (EN en la raíz, ES en /es/),
más sitemap.xml. Uso:  python3 tools/build_seo.py   (desde la raíz del repo)

Solo usa datos que ya están en index.html. Los datos que faltan (coordenadas,
precios, valoración global) NO se inventan: ver SEO-TODO.md.
"""
import html, json, os, datetime

SITE = "https://kalivillasph.com"
TODAY = datetime.date.today().isoformat()
WA = "https://wa.me/34685387928"
IG = "https://www.instagram.com/kalivillas/"
AIRBNB = {
    "kali": "https://www.airbnb.es/rooms/1267766687622805770",
    "lia": "https://www.airbnb.es/rooms/1347801658252844159",
}
OG_IMAGE = SITE + "/uploads/8657a179-1397-43a1-8bf4-9c1a56780257-a6dd2cdc.jpg"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
try:
    PRICING = json.load(open(os.path.join(ROOT, "data", "pricing.json"), encoding="utf-8"))
except Exception:
    PRICING = None

def img(p):
    return "/" + p

VILLAS = {
    "kali": {
        "name": "Bahay Kali",
        "hero": img("uploads/8657a179-1397-43a1-8bf4-9c1a56780257-a6dd2cdc.jpg"),
        "gallery": [
            ("uploads/8657a179-1397-43a1-8bf4-9c1a56780257-a6dd2cdc.jpg", "hammock", "hamaca"),
            ("uploads/be1914c6-a08c-4b10-bf58-2c610aaa54cb.jpg", "exterior", "exterior"),
            ("uploads/7046d24d-e71c-4060-bf67-8e94f0d25bc9.jpg", "living area", "salón"),
            ("uploads/5420d5b1-559e-4a2b-9bcc-23d255f71b4f.jpg", "bedroom", "dormitorio"),
            ("uploads/4763703d-f1fa-4fff-af71-87e98f3d54b2.jpg", "kitchen", "cocina"),
            ("uploads/6c9d32c2-b9cf-4fbd-9c87-94643ec81bf1.jpg", "terrace", "terraza"),
            ("uploads/5db401e5-d113-411a-bcae-09d26718a20d.jpg", "surrounding nature", "naturaleza"),
        ],
        "en": {
            "type": "Studio Villa",
            "tagline": "Cozy. Intimate. Slow mornings.",
            "title": "Bahay Kali · Private Studio Villa in El Nido, Palawan | Kali Villas",
            "desc": "Bahay Kali is a private studio villa for couples in El Nido, Palawan: Queen bed, private garden, outdoor hammock, equipped kitchen and Starlink WiFi. 5 min from Lio Beach.",
            "answer": "Bahay Kali is a private studio villa for two in El Nido, Palawan, set in a tropical garden 14 minutes from El Nido Town and 5 minutes from Lio Beach.",
            "body": "An intimate retreat for couples looking for calm. An open studio with a Queen bed, private garden, outdoor hammock and everything you need to disconnect. Mediterranean design among tropical vegetation, made for slow mornings and quiet nights.",
            "features": ["1 Queen bed", "Private garden", "Outdoor hammock", "Equipped kitchen", "Terrace", "Private bathroom", "Starlink WiFi", "Parking", "Self check-in"],
            "facts": [("Type", "Studio villa"), ("Best for", "Couples"), ("Bed", "1 Queen bed"), ("Bathroom", "Private"), ("Kitchen", "Equipped"), ("Outdoors", "Private garden, terrace, hammock"), ("WiFi", "Starlink, high speed"), ("Parking", "Yes"), ("Check-in", "Self check-in"), ("El Nido Town", "14 minutes"), ("Lio Beach", "5 minutes")],
        },
        "es": {
            "type": "Studio Villa",
            "tagline": "Acogedora. Íntima. Mañanas lentas.",
            "title": "Bahay Kali · Villa estudio privada en El Nido, Palawan | Kali Villas",
            "desc": "Bahay Kali es una villa estudio privada para parejas en El Nido, Palawan: cama Queen, jardín privado, hamaca exterior, cocina equipada y WiFi Starlink. A 5 min de Lio Beach.",
            "answer": "Bahay Kali es una villa estudio privada para dos personas en El Nido, Palawan, en un jardín tropical a 14 minutos de El Nido Town y a 5 de Lio Beach.",
            "body": "Un refugio íntimo para parejas que buscan tranquilidad. Un estudio abierto con cama Queen, jardín privado, hamaca exterior y todo lo necesario para desconectar del mundo. Diseño mediterráneo entre la vegetación tropical, pensado para mañanas lentas y noches en silencio.",
            "features": ["1 cama Queen", "Jardín privado", "Hamaca exterior", "Cocina equipada", "Terraza", "Baño privado", "WiFi Starlink", "Aparcamiento", "Self check-in"],
            "facts": [("Tipo", "Villa estudio"), ("Ideal para", "Parejas"), ("Cama", "1 cama Queen"), ("Baño", "Privado"), ("Cocina", "Equipada"), ("Exterior", "Jardín privado, terraza, hamaca"), ("WiFi", "Starlink, alta velocidad"), ("Aparcamiento", "Sí"), ("Check-in", "Self check-in"), ("El Nido Town", "14 minutos"), ("Lio Beach", "5 minutos")],
        },
    },
    "lia": {
        "name": "Bahay Lia",
        "hero": img("uploads/dqs%202025-10-18%20171644.395%205.JPG"),
        "gallery": [
            ("uploads/dqs%202025-10-18%20171644.395%205.JPG", "exterior", "exterior"),
            ("uploads/dqs%202025-10-18%20171645.095%205.JPG", "Mediterranean architecture", "arquitectura mediterránea"),
            ("uploads/dqs%202025-10-16%20143605.713%205.JPG", "interior", "interior"),
            ("uploads/dqs%202025-10-20%20073247.198%205.JPG", "bathroom", "baño"),
            ("uploads/dqs%202025-10-16%20143651.500%205.JPG", "private garden", "jardín privado"),
            ("uploads/dqs%202025-10-20%20162134.134%205.JPG", "entrance", "entrada"),
        ],
        "en": {
            "type": "One Bedroom Villa",
            "tagline": "Open spaces. Mediterranean soul. Room to breathe.",
            "title": "Bahay Lia · Private One-Bedroom Villa in El Nido, Palawan | Kali Villas",
            "desc": "Bahay Lia is a private one-bedroom villa in El Nido, Palawan: separate bedroom, living room, indoor bathtub, large covered terrace, private garden and Starlink WiFi.",
            "answer": "Bahay Lia is a private one-bedroom villa in El Nido, Palawan, surrounded by nature, 14 minutes from El Nido Town and 5 minutes from Lio Beach.",
            "body": "A one-bedroom villa with open, Mediterranean-inspired spaces surrounded by nature. Separate bedroom, living room, indoor bathtub, large covered terrace and private garden. Space, light and calm to breathe deeply and stay.",
            "features": ["Separate bedroom", "Living room", "Indoor bathtub", "Large covered terrace", "Outdoor terrace", "Kitchen", "Private garden", "Starlink WiFi", "Private bathroom", "Parking"],
            "facts": [("Type", "One-bedroom villa"), ("Bedroom", "Separate bedroom"), ("Living room", "Yes"), ("Bathroom", "Private, with indoor bathtub"), ("Kitchen", "Yes"), ("Outdoors", "Large covered terrace, outdoor terrace, private garden"), ("WiFi", "Starlink, high speed"), ("Parking", "Yes"), ("El Nido Town", "14 minutes"), ("Lio Beach", "5 minutes")],
        },
        "es": {
            "type": "One Bedroom Villa",
            "tagline": "Espacios abiertos. Alma mediterránea. Para respirar.",
            "title": "Bahay Lia · Villa privada de un dormitorio en El Nido, Palawan | Kali Villas",
            "desc": "Bahay Lia es una villa privada de un dormitorio en El Nido, Palawan: dormitorio independiente, salón, bañera interior, gran terraza cubierta, jardín privado y WiFi Starlink.",
            "answer": "Bahay Lia es una villa privada de un dormitorio en El Nido, Palawan, rodeada de naturaleza, a 14 minutos de El Nido Town y a 5 de Lio Beach.",
            "body": "Una villa de un dormitorio con espacios abiertos inspirados en el Mediterráneo, rodeada de naturaleza. Dormitorio independiente, salón, bañera interior, gran terraza cubierta y jardín privado. Amplitud, luz y calma para respirar hondo y quedarse.",
            "features": ["Dormitorio independiente", "Salón", "Bañera interior", "Gran terraza cubierta", "Terraza exterior", "Cocina", "Jardín privado", "WiFi Starlink", "Baño privado", "Aparcamiento"],
            "facts": [("Tipo", "Villa de un dormitorio"), ("Dormitorio", "Independiente"), ("Salón", "Sí"), ("Baño", "Privado, con bañera interior"), ("Cocina", "Sí"), ("Exterior", "Gran terraza cubierta, terraza exterior, jardín privado"), ("WiFi", "Starlink, alta velocidad"), ("Aparcamiento", "Sí"), ("El Nido Town", "14 minutos"), ("Lio Beach", "5 minutos")],
        },
    },
}

FAQ = {
    "en": [
        ("How do I get to Kali Villas?", "We are 14 minutes from El Nido Town and 5 minutes from Lio Beach. We send you the exact location and can arrange the transfer from the airport."),
        ("Do I need a scooter?", "It is not essential, but we recommend renting a scooter to move around freely. We can arrange it for you."),
        ("Do you offer transport?", "We can arrange an airport transfer on request (at an extra cost) and help with any other transport."),
        ("Are there restaurants nearby?", "Yes, there are plenty of options in El Nido Town and at Lio Beach. We also offer restaurant delivery to the villa."),
        ("Is there food delivery?", "Yes. You can order from local restaurants straight to your villa."),
        ("Is the internet fast?", "Yes. Both villas have high-speed Starlink WiFi, ideal for remote work."),
        ("Are pets allowed?", "Write to us and we will assess it case by case; we want everyone to enjoy the surroundings."),
        ("Is it safe?", "The surroundings are quiet, private and very safe. We are always available for anything you need."),
    ],
    "es": [
        ("¿Cómo llego a Kali Villas?", "Estamos a 14 minutos de El Nido Town y a 5 de Lio Beach. Te enviamos la ubicación exacta y podemos organizar el traslado desde el aeropuerto."),
        ("¿Necesito moto?", "No es imprescindible, pero recomendamos alquilar una scooter para moverte con libertad. Podemos gestionártela."),
        ("¿Tenéis transporte?", "Podemos organizarte el traslado al aeropuerto bajo petición (con coste adicional) y ayudarte con cualquier desplazamiento."),
        ("¿Hay restaurantes cerca?", "Sí, en El Nido Town y en Lio Beach hay muchísimas opciones. También ofrecemos delivery de restaurantes a la villa."),
        ("¿Hay delivery?", "Sí. Puedes pedir comida de restaurantes locales directamente a tu villa."),
        ("¿Hay internet rápido?", "Sí, contamos con WiFi Starlink de alta velocidad en ambas villas, ideal para trabajar en remoto."),
        ("¿Se admiten mascotas?", "Escríbenos y lo valoramos según el caso; queremos que todos disfruten del entorno."),
        ("¿Es seguro?", "El entorno es tranquilo, privado y muy seguro. Estamos siempre disponibles ante cualquier necesidad."),
    ],
}

AROUND = {
    "en": [
        ("Island hopping", "Tours A, B, C and D", "The classic way to see El Nido's lagoons and islands by boat."),
        ("Lio Beach", "5 minutes away", "The closest beach to Kali Villas."),
        ("Nacpan Beach", "Golden sand", "A long, wide beach on the coast of Palawan."),
        ("Duli Beach", "Surf and calm", "A quieter beach, known for surf."),
        ("Sunsets", "Some of Palawan's best", "Evenings are part of the El Nido experience."),
        ("Scooter routes", "Explore at your own pace", "A scooter is the easiest way to reach beaches and town."),
    ],
    "es": [
        ("Island hopping", "Tours A, B, C y D", "La forma clásica de conocer las lagunas e islas de El Nido en barco."),
        ("Lio Beach", "A 5 minutos", "La playa más cercana a Kali Villas."),
        ("Nacpan Beach", "Arena dorada", "Una playa larga y amplia en la costa de Palawan."),
        ("Duli Beach", "Surf y calma", "Una playa más tranquila, conocida por el surf."),
        ("Atardeceres", "Los mejores de Palawan", "Las tardes son parte de la experiencia en El Nido."),
        ("Rutas en scooter", "Explora a tu aire", "La scooter es la forma más fácil de llegar a playas y al pueblo."),
    ],
}

UI = {
    "en": {
        "lang": "en", "home": "Home", "villas": "Villas", "faq": "FAQ", "around": "Around El Nido",
        "book": "Book your stay", "book_villa": "Book {n}", "see_airbnb": "See it on Airbnb",
        "includes": "What's included", "space": "The space", "gallery": "Photos",
        "location": "Location", "loc_text": "El Nido, Palawan, Philippines. 14 minutes from El Nido Town and 5 minutes from Lio Beach. Private, quiet and surrounded by nature.",
        "other": "See the other villa", "faq_h": "Frequently asked questions", "faq_title": "FAQ · Staying at Kali Villas, El Nido",
        "faq_desc": "Answers about getting to Kali Villas, scooters, airport transfers, WiFi, food delivery and more.",
        "around_h": "Around Kali Villas", "around_title": "What to do near Kali Villas · El Nido, Palawan",
        "around_desc": "Island hopping tours A–D, Lio Beach, Nacpan, Duli and sunsets: what to see and do around Kali Villas in El Nido, Palawan.",
        "around_lead": "Kali Villas sits in the jungle, 14 minutes from El Nido Town and 5 minutes from Lio Beach. This is what is around.",
        "msg": "Hi! I'd like to book {n}.", "es_label": "Español", "en_label": "English",
        "foot": "Kali Villas · El Nido, Palawan, Philippines", "contact": "Contact on WhatsApp",
        "ask": "Still have questions?", "reviews": "Reviews", "about": "Our story", "getting": "Getting here", "facts": "At a glance", "updated": "Last updated", "related": "Keep reading", "book_short": "Book", "cta_h_a": "Your hideaway", "cta_h_b": "awaits.", "cta_p": "Tell us your dates and which villa you fell for. We reply personally.", "where": "Where to stay", "book_direct": "Book direct · 10% off",
    },
    "es": {
        "lang": "es", "home": "Inicio", "villas": "Villas", "faq": "FAQ", "around": "Alrededores de El Nido",
        "book": "Reservar tu estancia", "book_villa": "Reservar {n}", "see_airbnb": "Verla en Airbnb",
        "includes": "Qué incluye", "space": "El espacio", "gallery": "Fotos",
        "location": "Ubicación", "loc_text": "El Nido, Palawan, Filipinas. A 14 minutos de El Nido Town y a 5 minutos de Lio Beach. Privada, tranquila y rodeada de naturaleza.",
        "other": "Ver la otra villa", "faq_h": "Preguntas frecuentes", "faq_title": "FAQ · Alojarse en Kali Villas, El Nido",
        "faq_desc": "Respuestas sobre cómo llegar a Kali Villas, scooter, traslados al aeropuerto, WiFi, delivery de comida y más.",
        "around_h": "Alrededores de Kali Villas", "around_title": "Qué hacer cerca de Kali Villas · El Nido, Palawan",
        "around_desc": "Island hopping A–D, Lio Beach, Nacpan, Duli y atardeceres: qué ver y hacer cerca de Kali Villas en El Nido, Palawan.",
        "around_lead": "Kali Villas está en plena jungla, a 14 minutos de El Nido Town y a 5 de Lio Beach. Esto es lo que hay alrededor.",
        "msg": "¡Hola! Me gustaría reservar {n}.", "es_label": "Español", "en_label": "English",
        "foot": "Kali Villas · El Nido, Palawan, Filipinas", "contact": "Escríbenos por WhatsApp",
        "ask": "¿Alguna otra duda?", "reviews": "Opiniones", "about": "Nuestra historia", "getting": "Cómo llegar", "facts": "De un vistazo", "updated": "Actualizado", "related": "Sigue leyendo", "book_short": "Reservar", "cta_h_a": "Tu refugio", "cta_h_b": "te espera.", "cta_p": "Cuéntanos tus fechas y qué villa te enamora. Te respondemos personalmente.", "where": "Dónde alojarse", "book_direct": "Reserva directa · −10 %",
    },
}

import sys as _sys
_sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from de_content import DE_UI, DE_VILLAS, DE_GALLERY, DE_FAQ, DE_AROUND, DE_HOME
UI["de"] = {**UI["en"], **DE_UI}
for _k, _d in DE_VILLAS.items():
    VILLAS[_k]["de"] = _d
FAQ["de"] = DE_FAQ
AROUND["de"] = DE_AROUND
LANGS = ("en", "es", "de")
# Páginas que existen también en alemán (el resto enlaza a la versión en inglés)
DE_PATHS = ("/", "/villas/bahay-kali/", "/villas/bahay-lia/", "/faq/", "/el-nido/")
OG_LOCALE = {"en": "en_US", "es": "es_ES", "de": "de_DE"}

CSS = """
*{box-sizing:border-box}html{scroll-behavior:smooth}
body{margin:0;background:#EDE6D6;color:#232219;font:16px/1.7 'Manrope',system-ui,sans-serif;-webkit-font-smoothing:antialiased}
a{color:#A24E2C}a:hover{color:#6E3D28}
header.top{display:flex;flex-wrap:wrap;gap:14px;align-items:center;justify-content:space-between;padding:18px clamp(18px,5vw,60px);background:#232219}
header.top a{color:#EDE6D6;text-decoration:none;font-size:12px;letter-spacing:.16em;text-transform:uppercase;font-weight:700}
header.top .brand{font-family:'Cormorant Garamond',serif;font-style:italic;font-size:28px;letter-spacing:.02em;text-transform:lowercase;font-weight:500}
header.top nav{display:flex;flex-wrap:wrap;gap:20px;align-items:center}
.hero{position:relative;min-height:56vh;display:flex;align-items:flex-end;color:#EDE6D6;background:#232219 center/cover}
.hero:before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(46,30,20,.25),rgba(46,30,20,.8))}
.hero .in{position:relative;padding:clamp(28px,5vw,80px);max-width:1100px}
.kicker{margin:0 0 10px;font-size:11px;letter-spacing:.3em;text-transform:uppercase;color:#C89B7B;font-weight:700}
h1,h2,h3{font-family:'Cormorant Garamond',serif;font-weight:500;line-height:1;margin:0}
h1{font-size:clamp(44px,8vw,104px);letter-spacing:-.02em;font-weight:600}
h2{font-size:clamp(32px,4vw,54px);margin:0 0 18px}
.tag{color:rgba(237,230,214,.92);margin:14px 0 0;font:italic 500 clamp(18px,2vw,24px)/1.3 'Cormorant Garamond',serif}
main{max-width:1100px;margin:0 auto;padding:clamp(40px,6vw,90px) clamp(20px,5vw,60px)}
section{margin:0 0 clamp(40px,6vw,80px)}
.lead{font-size:clamp(18px,1.6vw,21px);line-height:1.7;max-width:60ch;color:#232219}
p{max-width:64ch;color:#4A4A3E}
ul.feat{list-style:none;padding:0;margin:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:0 30px}
ul.feat li{padding:12px 0;border-top:1px solid rgba(110,61,40,.18);color:#4A4A3E}
.btn{display:inline-block;padding:16px 30px;border-radius:100px;background:#6E3D28;color:#EDE6D6;text-decoration:none;font-size:12px;letter-spacing:.16em;text-transform:uppercase;font-weight:700;margin:6px 10px 6px 0}
.btn:hover{background:#A24E2C;color:#EDE6D6}
.btn.ghost{background:none;border:1px solid #6E3D28;color:#6E3D28}.btn.ghost:hover{background:#6E3D28;color:#EDE6D6}
.grid{columns:3 260px;column-gap:14px}.grid figure{margin:0 0 14px;break-inside:avoid;border-radius:3px;overflow:hidden}.grid img{width:100%;display:block}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.card{background:#fff;border:1px solid rgba(35,34,25,.08);border-radius:14px;padding:22px}.card h3{font-size:30px;margin-bottom:4px}.card .n{margin:0 0 8px;color:#A24E2C;font-size:11px;letter-spacing:.2em;text-transform:uppercase;font-weight:700}.card p{margin:0;font-size:15px}
table.facts{border-collapse:collapse;width:100%;max-width:720px}table.facts th,table.facts td{text-align:left;padding:11px 12px 11px 0;border-top:1px solid rgba(110,61,40,.18);font-size:15px;vertical-align:top}table.facts th{width:38%;color:#6E3D28;font-weight:700}table.facts td{color:#4A4A3E}
.quote{background:#fff;border:1px solid rgba(35,34,25,.08);border-radius:14px;padding:22px;margin:0 0 16px;break-inside:avoid}.quote p{margin:0 0 12px;white-space:pre-line;font-size:15px}.quote cite{font-style:normal;font-weight:700;font-size:14px;color:#232219}.quote small{display:block;color:#6A6A5C}

/* ===== Diseño igual que la web principal ===== */
#kvLogo{position:fixed;top:16px;left:24px;z-index:70;display:block;line-height:0}
#kvLogo img{width:clamp(52px,5vw,64px);height:clamp(52px,5vw,64px);border-radius:50%;object-fit:cover;box-shadow:0 4px 18px rgba(35,34,25,.28);background:#6E3D28}
#kvNavBar{position:fixed;top:0;left:0;right:0;z-index:60;display:flex;justify-content:flex-end;padding:20px 28px;pointer-events:none}
#kvNav{display:flex;gap:28px;align-items:center;font-size:11px;letter-spacing:.22em;text-transform:uppercase;color:#EDE6D6;font-weight:600;padding:15px 28px;border-radius:100px;background:rgba(46,30,20,.74);backdrop-filter:blur(14px);-webkit-backdrop-filter:blur(14px);border:1px solid rgba(237,230,214,.22);pointer-events:auto}
#kvNav a{color:#EDE6D6;text-decoration:none;opacity:.85}#kvNav a:hover{opacity:1;color:#EDE6D6}
#kvNav a.lang{border:1px solid rgba(237,230,214,.3);border-radius:100px;padding:6px 12px;font-size:10px;letter-spacing:.18em;opacity:1}
@media(max-width:820px){#kvLogo{top:12px;left:14px}#kvLogo img{width:44px;height:44px}#kvNavBar{padding:12px 14px;height:68px;align-items:center}#kvNav{gap:10px;padding:0 5px 0 18px;height:44px}#kvNav a:not(.keep){display:none}}
.hero{position:relative;min-height:64vh;display:flex;align-items:flex-end;color:#EDE6D6;background:#232219 center/cover}
.hero:before{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(46,30,20,.30),rgba(46,30,20,.82))}
.hero .in{position:relative;padding:clamp(120px,16vh,160px) clamp(24px,5vw,80px) clamp(36px,6vw,80px);max-width:1100px}
.hero h1{color:#EDE6D6}
main>section:last-child{margin-bottom:0}
.btn{padding:17px 34px;font-size:11px;letter-spacing:.2em;background:#A24E2C;color:#EDE6D6}.btn:hover{background:#6E3D28}
.btn.ghost{background:none;border:1px solid #A24E2C;color:#6E3D28}.btn.ghost:hover{background:#A24E2C;color:#EDE6D6}
.cta-band{background:#232219;color:#EDE6D6;padding:clamp(56px,7vw,110px) clamp(20px,5vw,60px)}
.cta-band .in{max-width:1080px;margin:0 auto}
.cta-band .kicker{color:#EAD6C4;letter-spacing:.36em;margin-bottom:16px}
.cta-band h2{font-weight:300;font-size:clamp(40px,5vw,72px);line-height:.98;color:#EDE6D6;margin:0 0 16px}.cta-band h2 em{font-style:italic;font-weight:400}
.cta-band p{color:rgba(237,230,214,.9);max-width:40ch;margin:0 0 24px}
.pill{display:inline-flex;align-items:center;justify-content:center;padding:17px 30px;border-radius:100px;font-size:12px;letter-spacing:.16em;text-transform:uppercase;font-weight:700;text-decoration:none;margin:6px 10px 6px 0}
.pill.light{background:#EDE6D6;color:#6E3D28}.pill.light:hover{background:#fff;color:#6E3D28}
.pill.line{border:1px solid rgba(237,230,214,.4);color:#EDE6D6;padding:10px 18px;font-size:11px;letter-spacing:.14em}.pill.line:hover{background:#EDE6D6;color:#6E3D28}
footer.site{background:#232219;color:rgba(237,230,214,.7);padding:40px clamp(20px,5vw,60px);display:flex;flex-wrap:wrap;gap:14px 28px;justify-content:space-between;align-items:center;font-size:12px;letter-spacing:.1em;border-top:1px solid rgba(237,230,214,.08)}
footer.site .brand{font:italic 500 24px 'Cormorant Garamond',serif;letter-spacing:.02em;color:#EDE6D6;text-transform:lowercase}
footer.site nav{display:flex;flex-wrap:wrap;gap:6px 18px}footer.site a{color:#EDE6D6;text-decoration:none}footer.site a:hover{color:#C89B7B}
details{border-top:1px solid rgba(110,61,40,.22);padding:16px 0}details:last-child{border-bottom:1px solid rgba(110,61,40,.22)}
summary{cursor:pointer;font:500 26px/1.2 'Cormorant Garamond',serif;list-style:none}summary::-webkit-details-marker{display:none}
summary:after{content:"+";float:right;color:#A24E2C}details[open] summary:after{content:"–"}
details p{margin:12px 0 0}
footer.bot{background:#232219;color:rgba(237,230,214,.75);padding:36px clamp(18px,5vw,60px);font-size:13px}
footer.bot a{color:#EDE6D6}footer.bot .links{display:flex;flex-wrap:wrap;gap:18px;margin-bottom:14px}
"""

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Cormorant+Garamond:ital,wght@0,400;0,500;0,600;1,500&family=Manrope:wght@400;600;700&display=swap" rel="stylesheet">')

e = html.escape

NEWPATH = {
    "reviews": {"en": "/reviews/", "es": "/opiniones/"},
    "about": {"en": "/about/", "es": "/nosotros/"},
    "getting": {"en": "/getting-here/", "es": "/como-llegar/"},
    "where": {"en": "/where-to-stay-in-el-nido/", "es": "/donde-alojarse-en-el-nido/"},
    "book": {"en": "/book/", "es": "/reservar/"},
}

def np_(key, lang):
    l = lang if lang in NEWPATH[key] else "en"
    return prefix(l) + NEWPATH[key][l]

def prefix(lang):
    return {"en": "", "es": "/es", "de": "/de"}[lang]

def url(lang, path):
    return f"{SITE}{prefix(lang)}{path}"

def alt_pair(path):
    d = {"en": url("en", path), "es": url("es", path)}
    if path in DE_PATHS:
        d["de"] = url("de", path)
    return d

def head(lang, path, title, desc, og_img, jsonld, home_alt=None, extra_head="", path_override=None):
    alts = home_alt or alt_pair(path)
    _canon = (SITE + path_override) if path_override else url(lang, path)
    if isinstance(jsonld, dict) and "@graph" in jsonld:
        jsonld["@graph"].append({"@type": "WebPage", "@id": _canon + "#webpage", "url": _canon, "name": title, "description": desc, "inLanguage": lang, "dateModified": TODAY, "isPartOf": {"@id": SITE + "/#website"}, "about": {"@id": SITE + "/#lodging"}})
    tags = [
        '<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">',
        f"<title>{e(title)}</title>",
        f'<meta name="description" content="{e(desc)}">',
        f'<link rel="canonical" href="{_canon}">',
        f'<link rel="alternate" hreflang="en" href="{alts["en"]}">',
        f'<link rel="alternate" hreflang="es" href="{alts["es"]}">',
        *([f'<link rel="alternate" hreflang="de" href="{alts["de"]}">'] if alts.get("de") else []),
        f'<link rel="alternate" hreflang="x-default" href="{alts["en"]}">',
        '<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1">',
        '<meta property="og:type" content="website"><meta property="og:site_name" content="Kali Villas">',
        f'<meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}">',
        f'<meta property="og:url" content="{_canon}"><meta property="og:image" content="{og_img}">',
        f'<meta property="og:locale" content="{OG_LOCALE[lang]}">',
        '<meta name="twitter:card" content="summary_large_image">',
        f'<meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{og_img}">',
        '<meta name="theme-color" content="#82432B">',
        '<link rel="icon" type="image/png" sizes="32x32" href="/icons/favicon-32.png"><link rel="apple-touch-icon" sizes="180x180" href="/icons/apple-touch-icon.png"><link rel="manifest" href="/manifest.webmanifest">',
        FONTS, f"<style>{CSS}</style>",
        f'<script type="application/ld+json">{json.dumps(jsonld, ensure_ascii=False)}</script>',
        extra_head,
    ]
    return "<head>" + "".join(tags) + "</head>"

HERO_IMG = "/uploads/5db401e5-d113-411a-bcae-09d26718a20d.jpg"
LOGO = "/uploads/LOGOS%20VILLAS_Mesa%20de%20trabajo%201%20copia%207.png"

def hero(kicker, h1, img=None, tag=""):
    return (f'<div class="hero" style="background-image:url(\'{img or HERO_IMG}\')"><div class="in">'
            f'<p class="kicker">{kicker}</p><h1>{h1}</h1>{tag}</div></div>')

def home_url(lang):
    return "/" if lang == "en" else prefix(lang) + "/"

def chrome_top(lang, other_path, alts=None):
    u = UI[lang]; p = prefix(lang)
    home = home_url(lang)
    if alts:
        sw = "".join(f'<a class="lang keep" href="{h}" hreflang="{l}" lang="{l}">{l.upper()}</a>' for l, h in alts.items() if l != lang)
    elif lang == "de":
        sw = (f'<a class="lang keep" href="{other_path}" hreflang="en" lang="en">EN</a>'
              f'<a class="lang keep" href="/es{other_path}" hreflang="es" lang="es">ES</a>')
    else:
        other = "es" if lang == "en" else "en"
        en_op, es_op = ("1", ".45") if lang == "en" else (".45", "1")
        sw = (f'<a class="lang keep" href="{prefix(other)}{other_path}" hreflang="{other}" lang="{other}"><span style="opacity:{en_op}">EN</span> / <span style="opacity:{es_op}">ES</span></a>')
        if other_path in DE_PATHS:
            sw += f'<a class="lang keep" href="/de{other_path}" hreflang="de" lang="de">DE</a>'
    return (f'<a id="kvLogo" href="{home}" aria-label="Kali Villas"><img src="{LOGO}" alt="Kali Villas" width="64" height="64"></a>'
            f'<nav id="kvNavBar" aria-label="Main"><div id="kvNav">'
            f'<a href="/#villas">Villas</a><a href="{np_("reviews", lang)}">{u["reviews"]}</a><a href="{np_("getting", lang)}">{u["getting"]}</a>'
            f'<a href="{p}/faq/">{u["faq"]}</a><a class="keep" href="{np_("book", lang)}" data-kvb="open">{u["book_short"]}</a>'
            f'{sw}'
            f'</div></nav>')

def chrome_bottom(lang):
    u = UI[lang]; p = prefix(lang)
    return (f'<section class="cta-band"><div class="in"><p class="kicker">{u["book"]}</p><h2>{u["cta_h_a"]} <em>{u["cta_h_b"]}</em></h2><p>{u["cta_p"]}</p>'
            f'<a class="pill light" href="{np_("book", lang)}" data-kvb="open">{u["book_direct"]}</a><a class="pill line" href="{WA}" rel="noopener">WhatsApp</a>'
            f'<a class="pill line" href="{IG}" rel="noopener">Instagram</a>'
            f'<a class="pill line" href="{AIRBNB["kali"]}" rel="noopener">Airbnb · Bahay Kali</a>'
            f'<a class="pill line" href="{AIRBNB["lia"]}" rel="noopener">Airbnb · Bahay Lia</a></div></section>'
            f'<footer class="site"><span class="brand">kali villas</span><nav><a href="{home_url(lang)}">{u["home"]}</a>'
            f'<a href="{p}/villas/bahay-kali/">Bahay Kali</a><a href="{p}/villas/bahay-lia/">Bahay Lia</a>'
            f'<a href="{np_("where", lang)}">{u["where"]}</a><a href="{p}/el-nido/">{u["around"]}</a><a href="{np_("getting", lang)}">{u["getting"]}</a>'
            f'<a href="{np_("reviews", lang)}">{u["reviews"]}</a><a href="{np_("about", lang)}">{u["about"]}</a><a href="{p}/faq/">{u["faq"]}</a></nav>'
            f'<span>{u["foot"]} · {u["updated"]} {TODAY}</span></footer><script src="/assets/reserva.js" defer></script>')

def cta(lang, name=None, villa=None):
    u = UI[lang]
    n = name or "Kali Villas"
    from urllib.parse import quote
    wa = f'{WA}?text={quote(u["msg"].format(n=n))}'
    q = f"?villa={villa}" if villa else ""
    return f'<a class="btn" href="{np_("book", lang)}{q}" data-kvb="{villa or "open"}">{u["book_direct"]}</a><a class="btn ghost" href="{wa}" rel="noopener">WhatsApp</a>'

def breadcrumb(lang, items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}

def write(rel, content):
    full = os.path.join(ROOT, rel.lstrip("/"), "index.html")
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)

pages = []  # (path, alt_path_en, alt_path_es) para el sitemap

def villa_page(lang, key):
    v = VILLAS[key]; t = v[lang]; u = UI[lang]; p = prefix(lang)
    path = f"/villas/bahay-{key}/"
    other_key = "lia" if key == "kali" else "kali"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Accommodation",
         "@id": url(lang, path) + "#villa", "name": f'{v["name"]} · {t["type"]}',
         "description": t["body"], "url": url(lang, path), "image": [SITE + "/" + g[0] for g in v["gallery"]][:6],
         "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": f, "value": True} for f in t["features"]],
         "containedInPlace": {"@id": SITE + "/#lodging"}, "inLanguage": lang,
         "occupancy": {"@type": "QuantitativeValue", "maxValue": 2, "unitText": "guests"},
         **({"offers": {"@type": "Offer", "url": url("es" if lang == "es" else "en", "/reservar/" if lang == "es" else "/book/"), "priceCurrency": PRICING.get("currency", "PHP"), "availability": "https://schema.org/InStock", "priceSpecification": {"@type": "UnitPriceSpecification", "price": PRICING["villas"][key]["directNight"], "priceCurrency": PRICING.get("currency", "PHP"), "unitText": "night"}}} if PRICING and key in PRICING.get("villas", {}) else {}),
         **({"bed": {"@type": "BedDetails", "numberOfBeds": 1, "typeOfBed": "Queen"}} if key == "kali" else {"numberOfBedrooms": 1})},
        breadcrumb(lang, [("Kali Villas", SITE + "/"), (v["name"], url(lang, path))]),
    ]}
    figs = "".join(
        f'<figure><img src="/{src}" alt="{e(v["name"] + " · " + (a_en if lang == "en" else DE_GALLERY.get(a_en, a_en) if lang == "de" else a_es) + " · El Nido, Palawan")}" loading="lazy"></figure>'
        for src, a_en, a_es in v["gallery"])
    feats = "".join(f"<li>{e(f)}</li>" for f in t["features"])
    facts = "".join(f"<tr><th scope=\"row\">{e(a)}</th><td>{e(b)}</td></tr>" for a, b in t["facts"])
    body = f"""<body>{chrome_top(lang, path)}
<div class="hero" style="background-image:url('{v["hero"]}')"><div class="in"><p class="kicker">{e(t["type"])} · El Nido · Palawan</p><h1>{e(v["name"])}</h1><p class="tag">{e(t["tagline"])}</p></div></div>
<main>
<section><p class="lead">{e(t["answer"])}</p>{cta(lang, v["name"], key)}<a class="btn ghost" href="{AIRBNB[key]}" rel="noopener" target="_blank">{u["see_airbnb"]}</a></section>
<section><h2>{u["space"]}</h2><p>{e(t["body"])}</p></section>
<section><h2>{u["facts"]}</h2><table class="facts">{facts}</table></section>
<section><h2>{u["includes"]}</h2><ul class="feat">{feats}</ul></section>
<section><h2>{u["gallery"]}</h2><div class="grid">{figs}</div></section>
<section><h2>{u["location"]}</h2><p>{e(u["loc_text"])}</p><p><a href="{p}/el-nido/">{u["around"]} →</a> · <a href="{p}/faq/">{u["faq"]} →</a> · <a href="{p}/villas/bahay-{other_key}/">{u["other"]}: {VILLAS[other_key]["name"]} →</a></p>
<p>{u["related"]}: <a href="{np_("getting", lang)}">{u["getting"]}</a> · <a href="{np_("reviews", lang)}">{u["reviews"]}</a> · <a href="{np_("about", lang)}">{u["about"]}</a></p></section>
</main>{chrome_bottom(lang)}</body>"""
    write(p + path, f'<!doctype html><html lang="{lang}">' + head(lang, path, t["title"], t["desc"], SITE + v["hero"], ld) + body + "</html>")
    pages.append(path)

def faq_page(lang):
    u = UI[lang]; p = prefix(lang); path = "/faq/"
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ[lang]]},
        breadcrumb(lang, [("Kali Villas", SITE + "/"), (u["faq"], url(lang, path))])]}
    items = "".join(f"<details{' open' if i == 0 else ''}><summary>{e(q)}</summary><p>{e(a)}</p></details>" for i, (q, a) in enumerate(FAQ[lang]))
    body = f"""<body>{chrome_top(lang, path)}
{hero("Kali Villas · El Nido", u["faq_h"])}<main><section style="margin-top:36px">{items}</section>
<section><h2>{u["ask"]}</h2>{cta(lang)}</section></main>{chrome_bottom(lang)}</body>"""
    write(p + path, f'<!doctype html><html lang="{lang}">' + head(lang, path, u["faq_title"], u["faq_desc"], OG_IMAGE, ld) + body + "</html>")
    pages.append(path)

def around_page(lang):
    u = UI[lang]; p = prefix(lang); path = "/el-nido/"
    ld = {"@context": "https://schema.org", "@graph": [breadcrumb(lang, [("Kali Villas", SITE + "/"), (u["around"], url(lang, path))])]}
    cards = "".join(f'<div class="card"><p class="n">{e(n)}</p><h3>{e(t)}</h3><p>{e(d)}</p></div>' for t, n, d in AROUND[lang])
    body = f"""<body>{chrome_top(lang, path)}
{hero("El Nido · Palawan", u["around_h"])}<main>
<section style="margin-top:28px"><p class="lead">{e(u["around_lead"])}</p></section>
<section><div class="cards">{cards}</div></section>
<section><p><a href="{GUIDE_PATH[lang]}">{GUIDE[lang]["h1"]} →</a></p></section>
<section><h2>{u["villas"]}</h2><p><a href="{p}/villas/bahay-kali/">Bahay Kali ({e(VILLAS["kali"][lang]["type"])})</a> · <a href="{p}/villas/bahay-lia/">Bahay Lia ({e(VILLAS["lia"][lang]["type"])})</a></p>{cta(lang)}</section>
</main>{chrome_bottom(lang)}</body>"""
    write(p + path, f'<!doctype html><html lang="{lang}">' + head(lang, path, u["around_title"], u["around_desc"], OG_IMAGE, ld) + body + "</html>")
    pages.append(path)

def es_home():
    # Portada estática en español (la raíz "/" es la app en inglés por defecto).
    lang = "es"; u = UI[lang]; path = "/"
    title = "Kali Villas · Villas privadas en El Nido, Palawan"
    desc = "Dos villas privadas de diseño mediterráneo escondidas en la jungla de El Nido, Palawan. A 5 min de Lio Beach, con WiFi Starlink y jardín privado. Reserva directa."
    alts = {"en": SITE + "/", "es": SITE + "/es/", "de": SITE + "/de/"}
    ld = {"@context": "https://schema.org", "@graph": [breadcrumb(lang, [("Kali Villas", SITE + "/es/")])]}
    cards = "".join(
        f'<div class="card"><p class="n">{e(VILLAS[k][lang]["type"])}</p><h3>{e(VILLAS[k]["name"])}</h3><p>{e(VILLAS[k][lang]["tagline"])}</p><p><a href="/es/villas/bahay-{k}/">Ver {e(VILLAS[k]["name"])} →</a></p></div>'
        for k in ("kali", "lia"))
    body = f"""<body>{chrome_top(lang, "/")}
<div class="hero" style="background-image:url('{VILLAS["kali"]["hero"]}')"><div class="in"><p class="kicker">El Nido · Palawan · Filipinas</p><h1>Tu refugio escondido en la jungla</h1><p class="tag">Diseño mediterráneo, en El Nido.</p></div></div>
<main><section><p class="lead">Kali Villas son dos villas privadas en El Nido, Palawan: Bahay Kali, un estudio para parejas, y Bahay Lia, una villa de un dormitorio. Están a 14 minutos de El Nido Town y a 5 de Lio Beach, con WiFi Starlink, jardín privado y cocina.</p>{cta(lang)}</section>
<section><h2>{u["villas"]}</h2><div class="cards">{cards}</div></section>
<section><p><a href="/es/el-nido/">{u["around"]} →</a> · <a href="/es/faq/">{u["faq"]} →</a> · <a href="/">Ver la web completa →</a></p></section></main>{chrome_bottom(lang)}</body>"""
    write("/es", f'<!doctype html><html lang="es">' + head(lang, "/", title, desc, OG_IMAGE, ld, home_alt=alts) + body + "</html>")


GUIDE_PATH = {"en": "/best-time-to-visit-el-nido/", "es": "/es/mejor-epoca-para-visitar-el-nido/", "de": "/de/beste-reisezeit-el-nido/"}
GUIDE = {
    "en": {
        "title": "Best time to visit El Nido, Palawan: seasons and weather | Kali Villas",
        "desc": "When to go to El Nido: dry season, wet season and what each means for island hopping, crowds and prices. A practical guide from Kali Villas, near Lio Beach.",
        "kicker": "El Nido · Palawan", "h1": "Best time to visit El Nido",
        "lead": "El Nido has a dry season and a wet season. Most travel guides put the best weather for beaches and island hopping between roughly November or December and May, with February and March usually the driest. Sources disagree a little on the exact months, so treat the dates below as a guide, not a guarantee.",
        "secs": [
            ("Dry season: about December to May", "Expect mostly sunny days, calmer seas and the best conditions for island hopping tours A to D. It is also the busiest and most expensive time, so book your villa and your tours early."),
            ("Wet season: about June to October", "There is more rain and storms can pass through, and boat tours may be cancelled when the sea is rough. In exchange you get fewer visitors, a very green jungle and lower prices."),
            ("The months in between", "November and the end of the dry season can go either way. Plan some flexibility into your days and check the forecast before you book a boat trip."),
            ("What this means at Kali Villas", "Our villas are in the jungle, 14 minutes from El Nido Town and 5 minutes from Lio Beach. Rates are lower in the low season, and booking direct is 10% below Airbnb. Write to us on WhatsApp if you would like to know what the weather has been like lately."),
        ],
        "faq": [("When is the best time to visit El Nido?", "Most guides recommend the dry season, from roughly November or December to May. February and March are usually the driest months."),
                ("Is it worth going to El Nido in the rainy season?", "It can be, if you are flexible: there are fewer people and lower prices, but more rain and some boat tours may be cancelled in bad weather."),
                ("Is El Nido busier at certain times?", "Yes. The dry season is the busiest, so book accommodation and tours early.")],
        "cta": "See the villas", "faq_h": "Quick answers",
    },
    "es": {
        "title": "Mejor época para visitar El Nido, Palawan: temporadas y clima | Kali Villas",
        "desc": "Cuándo ir a El Nido: temporada seca, temporada de lluvias y qué significa cada una para el island hopping, la afluencia y los precios. Guía práctica de Kali Villas, cerca de Lio Beach.",
        "kicker": "El Nido · Palawan", "h1": "Mejor época para visitar El Nido",
        "lead": "El Nido tiene una temporada seca y una de lluvias. La mayoría de las guías sitúan el mejor tiempo para playas e island hopping entre noviembre o diciembre y mayo, con febrero y marzo como los meses más secos. Las fuentes no coinciden del todo en los meses exactos, así que tómalo como orientación y no como garantía.",
        "secs": [
            ("Temporada seca: de diciembre a mayo, aproximadamente", "Se esperan días soleados, mar más tranquilo y las mejores condiciones para los tours de island hopping A a D. Es también la época con más gente y más cara, así que conviene reservar villa y tours con tiempo."),
            ("Temporada de lluvias: de junio a octubre, aproximadamente", "Llueve más, pueden pasar tormentas y los tours en barco a veces se cancelan si el mar está agitado. A cambio hay menos visitantes, la jungla está muy verde y los precios son más bajos."),
            ("Los meses intermedios", "Noviembre y el final de la temporada seca pueden ir en un sentido o en otro. Deja margen en tus planes y mira la previsión antes de reservar una excursión en barco."),
            ("Qué significa esto en Kali Villas", "Nuestras villas están en la jungla, a 14 minutos de El Nido Town y a 5 minutos de Lio Beach. Las tarifas son más bajas en temporada baja y reservar directo sale un 10 % por debajo de Airbnb. Escríbenos por WhatsApp si quieres saber qué tiempo ha hecho últimamente."),
        ],
        "faq": [("¿Cuál es la mejor época para visitar El Nido?", "La mayoría de las guías recomiendan la temporada seca, de noviembre o diciembre a mayo, más o menos. Febrero y marzo suelen ser los meses más secos."),
                ("¿Merece la pena ir a El Nido en temporada de lluvias?", "Puede merecerla si eres flexible: hay menos gente y precios más bajos, pero llueve más y algunos tours en barco pueden cancelarse con mal tiempo."),
                ("¿Hay épocas con más gente en El Nido?", "Sí. La temporada seca es la más concurrida, así que conviene reservar alojamiento y tours con antelación.")],
        "cta": "Ver las villas", "faq_h": "Respuestas rápidas",
    },
    "de": {
        "title": "Beste Reisezeit für El Nido, Palawan: Jahreszeiten und Wetter | Kali Villas",
        "desc": "Wann nach El Nido reisen: Trockenzeit, Regenzeit und was beides für Island Hopping, Besucherzahlen und Preise bedeutet. Ein praktischer Leitfaden der Kali Villas, nahe Lio Beach.",
        "kicker": "El Nido · Palawan", "h1": "Beste Reisezeit für El Nido",
        "lead": "El Nido hat eine Trockenzeit und eine Regenzeit. Die meisten Reiseführer sehen das beste Wetter für Strand und Island Hopping etwa zwischen November oder Dezember und Mai, wobei Februar und März meist am trockensten sind. Die Quellen sind sich bei den genauen Monaten nicht ganz einig – die Angaben sind daher eine Orientierung, keine Garantie.",
        "secs": [
            ("Trockenzeit: etwa Dezember bis Mai", "Sie können meist sonnige Tage, ruhigere See und die besten Bedingungen für die Island-Hopping-Touren A bis D erwarten. Es ist auch die belebteste und teuerste Zeit – buchen Sie Villa und Touren daher frühzeitig."),
            ("Regenzeit: etwa Juni bis Oktober", "Es regnet mehr, Stürme können durchziehen, und Bootstouren fallen bei rauer See manchmal aus. Dafür gibt es weniger Besucher, einen sehr grünen Dschungel und niedrigere Preise."),
            ("Die Monate dazwischen", "November und das Ende der Trockenzeit können so oder so ausfallen. Planen Sie etwas Spielraum ein und prüfen Sie die Vorhersage, bevor Sie eine Bootstour buchen."),
            ("Was das für die Kali Villas bedeutet", "Unsere Villen liegen im Dschungel, 14 Minuten von El Nido Town und 5 Minuten vom Lio Beach entfernt. In der Nebensaison sind die Preise niedriger, und bei Direktbuchung zahlen Sie 10 % weniger als bei Airbnb. Schreiben Sie uns per WhatsApp, wenn Sie wissen möchten, wie das Wetter zuletzt war."),
        ],
        "faq": [("Wann ist die beste Reisezeit für El Nido?", "Die meisten Reiseführer empfehlen die Trockenzeit, ungefähr von November oder Dezember bis Mai. Februar und März sind meist die trockensten Monate."),
                ("Lohnt sich El Nido in der Regenzeit?", "Das kann es, wenn Sie flexibel sind: Es ist weniger los und günstiger, dafür regnet es mehr und manche Bootstouren können bei schlechtem Wetter ausfallen."),
                ("Ist in El Nido zu bestimmten Zeiten mehr los?", "Ja. Die Trockenzeit ist am belebtesten, buchen Sie Unterkunft und Touren deshalb frühzeitig.")],
        "cta": "Die Villen ansehen", "faq_h": "Kurze Antworten",
    },
}

def guide_page(lang):
    g = GUIDE[lang]; u = UI[lang]
    path_rel = GUIDE_PATH[lang]
    alts = {l: SITE + GUIDE_PATH[l] for l in LANGS}
    ld = {"@context": "https://schema.org", "@graph": [
        {"@type": "Article", "@id": SITE + path_rel + "#article", "headline": g["h1"], "description": g["desc"], "inLanguage": lang,
         "dateModified": TODAY, "author": {"@id": SITE + "/#lodging"}, "publisher": {"@id": SITE + "/#lodging"}, "image": OG_IMAGE},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in g["faq"]]},
        breadcrumb(lang, [("Kali Villas", SITE + home_url(lang)), (g["h1"], SITE + path_rel)])]}
    secs = "".join(f"<section><h2>{e(h)}</h2><p>{e(x)}</p></section>" for h, x in g["secs"])
    faq = "".join(f"<details{' open' if i == 0 else ''}><summary>{e(q)}</summary><p>{e(a)}</p></details>" for i, (q, a) in enumerate(g["faq"]))
    body = f"""<body>{chrome_top(lang, path_rel, alts={l: GUIDE_PATH[l] for l in LANGS})}
{hero(g["kicker"], e(g["h1"]))}<main>
<section style="margin-top:28px"><p class="lead">{e(g["lead"])}</p></section>{secs}
<section><h2>{e(g["faq_h"])}</h2>{faq}</section>
<section><p><a href="{prefix(lang)}/villas/bahay-kali/">Bahay Kali</a> · <a href="{prefix(lang)}/villas/bahay-lia/">Bahay Lia</a> · <a href="{prefix(lang)}/el-nido/">{u["around"]}</a></p>{cta(lang)}</section>
</main>{chrome_bottom(lang)}</body>"""
    # la ruta de escritura ya incluye el prefijo de idioma
    full = os.path.join(ROOT, path_rel.lstrip("/"), "index.html")
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w", encoding="utf-8").write(f'<!doctype html><html lang="{lang}">' + head(lang, "/", g["title"], g["desc"], OG_IMAGE, ld, home_alt=alts, path_override=path_rel) + body + "</html>")

def de_home():
    lang = "de"; u = UI[lang]; path = "/"; h = DE_HOME
    alts = {"en": SITE + "/", "es": SITE + "/es/", "de": SITE + "/de/"}
    ld = {"@context": "https://schema.org", "@graph": [breadcrumb(lang, [("Kali Villas", SITE + "/de/")])]}
    cards = "".join(
        f'<div class="card"><p class="n">{e(VILLAS[k][lang]["type"])}</p><h3>{e(VILLAS[k]["name"])}</h3><p>{e(VILLAS[k][lang]["tagline"])}</p><p><a href="/de/villas/bahay-{k}/">{e(VILLAS[k]["name"])} {h["see"]} →</a></p></div>'
        for k in ("kali", "lia"))
    body = f"""<body>{chrome_top(lang, "/")}
<div class="hero" style="background-image:url('{VILLAS["kali"]["hero"]}')"><div class="in"><p class="kicker">{h["kicker"]}</p><h1>{h["h1"]}</h1><p class="tag">{h["tag"]}</p></div></div>
<main><section><p class="lead">{h["lead"]}</p>{cta(lang)}</section>
<section><h2>{u["villas"]}</h2><div class="cards">{cards}</div></section>
<section><p><a href="/de/el-nido/">{u["around"]} →</a> · <a href="/de/faq/">{u["faq"]} →</a> · <a href="/">{h["full"]} →</a></p></section></main>{chrome_bottom(lang)}</body>"""
    write("/de", f'<!doctype html><html lang="de">' + head(lang, "/", h["title"], h["desc"], OG_IMAGE, ld, home_alt=alts) + body + "</html>")

EXTRA = [{"en": GUIDE_PATH["en"], "es": GUIDE_PATH["es"], "de": GUIDE_PATH["de"], "pri": "0.7"}]  # {"en": ruta_en, "es": ruta_es (con /es/), "de": ruta_de, "pri":, "freq":}

def sitemap():
    def imgs(path):
        for k, v in VILLAS.items():
            if path == f"/villas/bahay-{k}/":
                return [SITE + "/" + g[0] for g in v["gallery"]]
        return []
    entries = [(SITE + "/", SITE + "/es/", SITE + "/de/", "1.0", "weekly", [])]
    for pth in dict.fromkeys(pages):
        de = SITE + "/de" + pth if pth in DE_PATHS else None
        entries.append((SITE + pth, SITE + "/es" + pth, de, "0.9" if "villas" in pth else "0.7", "monthly", imgs(pth)))
    for x in EXTRA:
        entries.append((SITE + x["en"], SITE + x["es"], (SITE + x["de"]) if x.get("de") else None, x.get("pri", "0.6"), x.get("freq", "monthly"), []))
    xml = ['<?xml version="1.0" encoding="UTF-8"?>',
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml" xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">']
    def block(loc, en, es, de, pri, freq, im):
        ims = "".join(f"<image:image><image:loc>{html.escape(i)}</image:loc></image:image>" for i in im)
        dl = f'<xhtml:link rel="alternate" hreflang="de" href="{de}"/>' if de else ""
        return (f"<url><loc>{loc}</loc><lastmod>{TODAY}</lastmod><changefreq>{freq}</changefreq><priority>{pri}</priority>"
                f'<xhtml:link rel="alternate" hreflang="en" href="{en}"/><xhtml:link rel="alternate" hreflang="es" href="{es}"/>{dl}'
                f'<xhtml:link rel="alternate" hreflang="x-default" href="{en}"/>{ims}</url>')
    for en, es, de, pri, freq, im in entries:
        for loc in [en, es] + ([de] if de else []):
            xml.append(block(loc, en, es, de, pri, freq, im))
    xml.append("</urlset>")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8") as f:
        f.write("\n".join(xml) + "\n")

if __name__ == "__main__":
    for lang in ("en", "es", "de"):
        for k in ("kali", "lia"):
            villa_page(lang, k)
        faq_page(lang); around_page(lang)
    es_home(); de_home()
    for _l in LANGS:
        guide_page(_l)
    # la portada hecha a mano (index.html) debe declarar también la versión alemana
    _ix = os.path.join(ROOT, "index.html"); _h = open(_ix, encoding="utf-8").read()
    if 'hreflang="de"' not in _h:
        _h = _h.replace('<link rel="alternate" hreflang="es" href="https://kalivillasph.com/es/">', '<link rel="alternate" hreflang="es" href="https://kalivillasph.com/es/"><link rel="alternate" hreflang="de" href="https://kalivillasph.com/de/">', 1)
        _h = _h.replace('<a href="/es/" hreflang="es" lang="es">Español</a>', '<a href="/es/" hreflang="es" lang="es">Español</a>\n    <a href="/de/" hreflang="de" lang="de">Deutsch</a>', 1)
        open(_ix, "w", encoding="utf-8").write(_h)
    import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.modules["build_seo"] = sys.modules["__main__"]
    import build_geo; build_geo.run()
    sitemap()
    print("OK: páginas estáticas, home parcheada, llms.txt, llms-full.txt, 404.html y sitemap.xml")
