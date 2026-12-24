"""Capa extra de SEO/GEO: páginas de historia, opiniones y cómo llegar, parche de la home
(JSON-LD ampliado + noscript con todo el contenido), llms.txt, llms-full.txt y 404.html.
Se ejecuta desde build_seo.py. Solo usa datos que ya están en index.html."""
import html, json, os, re
import build_seo as B

e = html.escape
ROOT, SITE, TODAY = B.ROOT, B.SITE, B.TODAY

MONTHS = {"enero": "January", "febrero": "February", "marzo": "March", "abril": "April", "mayo": "May", "junio": "June",
          "julio": "July", "agosto": "August", "septiembre": "September", "octubre": "October", "noviembre": "November", "diciembre": "December"}

def load_reviews():
    src = open(os.path.join(ROOT, "index.html"), encoding="utf-8").read()
    m = re.search(r"reviews = (\[.*?\n  \]);", src, re.S)
    return json.loads(m.group(1))

def r_meta(meta, lang):
    if lang == "es":
        return meta
    meta = re.sub(r"(\d+) años en Airbnb", r"\1 years on Airbnb", meta)
    return meta.replace("Canadá", "Canada")

def r_date(d, lang):
    if lang == "es":
        return d
    mo, _, yr = d.partition(" de ")
    return f"{MONTHS.get(mo, mo).strip()} {yr}"

STORY = {
    "en": {
        "h1": "A small project, made as a family.",
        "p": ["We are Elena and Daniel. She designs, he builds, and Kali Villas is the result of doing it together: we designed and built each villa ourselves, from the structure to the last detail.",
              "It is a small family project and we want it to stay that way. We prefer a few well-cared-for villas to many without soul, and being close to every guest: recommending a beach, arranging a scooter or solving whatever you need during your stay.",
              "Mediterranean inspiration, tropical nature and a simple goal: that you feel comfortable and at home from day one."],
        "path": "Our path", "steps": ["Spain", "Travels", "Philippines", "Construction", "Kali Villas"],
        "title": "Our story · Kali Villas, a small family-built project in El Nido",
        "desc": "Elena designs, Daniel builds. Kali Villas is a small family project in El Nido, Palawan: every villa designed and built by us, from the structure to the last detail.",
    },
    "es": {
        "h1": "Un proyecto pequeño, hecho en familia.",
        "p": ["Somos Elena y Daniel. Ella diseña, él construye, y Kali Villas es el resultado de hacerlo juntos: cada villa la hemos proyectado y levantado nosotros, desde la estructura hasta el último detalle.",
              "Es un proyecto pequeño y familiar, y queremos que siga siéndolo. Preferimos pocas villas bien cuidadas a muchas sin alma, y estar cerca de cada huésped: recomendarte una playa, organizarte una moto o resolver lo que necesites durante tu estancia.",
              "Inspiración mediterránea, naturaleza tropical y un objetivo sencillo: que te sientas cómodo y como en casa desde el primer día."],
        "path": "Nuestro camino", "steps": ["España", "Viajes", "Filipinas", "Construcción", "Kali Villas"],
        "title": "Nuestra historia · Kali Villas, un proyecto familiar en El Nido",
        "desc": "Elena diseña, Daniel construye. Kali Villas es un proyecto familiar en El Nido, Palawan: cada villa proyectada y levantada por nosotros, desde la estructura hasta el último detalle.",
    },
}

REVIEWS_TXT = {
    "en": {
        "h1": "What our guests say", "title": "Guest reviews · Kali Villas, El Nido (from Airbnb)",
        "desc": "Real guest reviews of Kali Villas in El Nido, Palawan, taken from our Airbnb listings for Bahay Kali and Bahay Lia.",
        "lead": "These reviews come from our Airbnb listings. They are shown in the language the guest wrote them in.",
        "themes_h": "What guests mention most",
        "themes": ["Hosts who are responsive and helpful: they arrange pickups, scooters and restaurant delivery, and share local tips.",
                   "A quiet, secluded place surrounded by nature, away from the noise of El Nido town.",
                   "Design and character: several guests say it looks even better than the photos.",
                   "Good to know: the location is remote, so a scooter makes getting around easier; the paths can get muddy when it rains; and a few guests mention roosters at night."],
        "see": "See the reviews on Airbnb",
    },
    "es": {
        "h1": "Lo que dicen nuestros huéspedes", "title": "Opiniones de huéspedes · Kali Villas, El Nido (de Airbnb)",
        "desc": "Opiniones reales de huéspedes de Kali Villas en El Nido, Palawan, tomadas de nuestros anuncios de Airbnb de Bahay Kali y Bahay Lia.",
        "lead": "Estas opiniones vienen de nuestros anuncios de Airbnb. Se muestran en el idioma en que las escribió cada huésped.",
        "themes_h": "Lo que más mencionan los huéspedes",
        "themes": ["Anfitriones atentos y que responden rápido: organizan recogidas, scooters y delivery de restaurantes, y dan consejos locales.",
                   "Un lugar tranquilo y apartado, rodeado de naturaleza, lejos del ruido del pueblo de El Nido.",
                   "Diseño y personalidad: varios huéspedes dicen que es aún mejor que en las fotos.",
                   "Conviene saber: la ubicación es apartada, así que una scooter facilita moverse; los caminos pueden embarrarse cuando llueve; y algunos huéspedes mencionan los gallos por la noche."],
        "see": "Ver las opiniones en Airbnb",
    },
}

GETTING = {
    "en": {
        "h1": "How to get to Kali Villas", "title": "How to get to Kali Villas · El Nido, Palawan",
        "desc": "Where Kali Villas is, how far it is from El Nido Town and Lio Beach, whether you need a scooter, airport transfers, food delivery and what to know before you arrive.",
        "lead": "Kali Villas is in the jungle outside El Nido town: 14 minutes from El Nido Town and 5 minutes from Lio Beach. We send you the exact location when you book.",
        "sections": [
            ("Distances", "El Nido Town is 14 minutes away and Lio Beach is 5 minutes away. Restaurants, shops and tour operators are in El Nido Town and around Lio Beach."),
            ("Do you need a scooter?", "It is not essential, but we recommend renting one to move around freely. Many guests do. We can arrange the scooter rental for you."),
            ("Transfers", "We can organize an airport transfer on request, at an extra cost, and help with any other transfer. Guests have also found it useful to have a tricycle pickup from the El Nido bus terminal arranged in advance. Ask us when you book."),
            ("Food", "There are plenty of restaurants in El Nido Town and at Lio Beach. We also offer restaurant delivery straight to your villa, and both villas have a kitchen."),
            ("Good to know", "The villas are private and quiet, surrounded by nature. The last stretch of road can be rough and muddy after rain, and the area is rural, so you may hear roosters at night. Both villas have high-speed Starlink WiFi."),
        ],
    },
    "es": {
        "h1": "Cómo llegar a Kali Villas", "title": "Cómo llegar a Kali Villas · El Nido, Palawan",
        "desc": "Dónde está Kali Villas, a cuánto queda de El Nido Town y Lio Beach, si necesitas scooter, traslados al aeropuerto, delivery de comida y qué saber antes de llegar.",
        "lead": "Kali Villas está en la jungla a las afueras de El Nido: a 14 minutos de El Nido Town y a 5 minutos de Lio Beach. Te enviamos la ubicación exacta al reservar.",
        "sections": [
            ("Distancias", "El Nido Town está a 14 minutos y Lio Beach a 5 minutos. Los restaurantes, tiendas y operadores de tours están en El Nido Town y alrededor de Lio Beach."),
            ("¿Necesitas scooter?", "No es imprescindible, pero recomendamos alquilar una para moverte con libertad. Muchos huéspedes lo hacen. Podemos gestionarte el alquiler."),
            ("Traslados", "Podemos organizarte el traslado desde el aeropuerto bajo petición, con coste adicional, y ayudarte con cualquier otro desplazamiento. A algunos huéspedes les ha venido bien tener acordada de antemano una recogida en triciclo desde la terminal de autobuses de El Nido. Pregúntanos al reservar."),
            ("Comida", "Hay muchos restaurantes en El Nido Town y en Lio Beach. También ofrecemos delivery de restaurantes a la villa, y ambas villas tienen cocina."),
            ("Conviene saber", "Las villas son privadas y tranquilas, rodeadas de naturaleza. El último tramo del camino puede estar duro y con barro después de la lluvia, y al ser una zona rural es posible oír gallos por la noche. Ambas villas tienen WiFi Starlink de alta velocidad."),
        ],
    },
}

def page(lang, key, title, desc, graph_extra, body_main, other_path, og=None, hero=None, h1=None, extra_head="", scripts=""):
    path = B.NEWPATH[key][lang]
    alt = {"en": SITE + B.NEWPATH[key]["en"], "es": SITE + "/es" + B.NEWPATH[key]["es"]}
    ld = {"@context": "https://schema.org", "@graph": [B.breadcrumb(lang, [("Kali Villas", SITE + ("/" if lang == "en" else "/es/")), (title.split(" · ")[0], B.url(lang, path))])] + graph_extra}
    body = f"<body>{B.chrome_top(lang, other_path)}{body_main}{B.chrome_bottom(lang)}{scripts}</body>"
    B.write(B.prefix(lang) + path, f'<!doctype html><html lang="{lang}">' + B.head(lang, path, title, desc, og or B.OG_IMAGE, ld, home_alt=alt, extra_head=extra_head) + body + "</html>")

def about_page(lang):
    t = STORY[lang]; u = B.UI[lang]
    steps = "".join(f"<li>{e(s)}</li>" for s in t["steps"])
    main = f"""{B.hero("Kali Villas · El Nido", e(t["h1"]))}<main>
<section style="margin-top:28px"><p class="lead">{e(t["p"][0])}</p>{"".join(f"<p>{e(x)}</p>" for x in t["p"][1:])}</section>
<section><h2>{e(t["path"])}</h2><ol class="feat" style="list-style:none;padding:0">{steps}</ol></section>
<section><h2>{u["villas"]}</h2><p><a href="{B.prefix(lang)}/villas/bahay-kali/">Bahay Kali</a> · <a href="{B.prefix(lang)}/villas/bahay-lia/">Bahay Lia</a> · <a href="{B.np_("reviews", lang)}">{u["reviews"]}</a></p>{B.cta(lang)}</section></main>"""
    other = B.NEWPATH["about"]["es" if lang == "en" else "en"]
    extra = [{"@type": "AboutPage", "@id": B.url(lang, B.NEWPATH["about"][lang]) + "#about", "about": {"@id": SITE + "/#lodging"}}]
    page(lang, "about", t["title"], t["desc"], extra, main, other)

def reviews_page(lang):
    t = REVIEWS_TXT[lang]; u = B.UI[lang]
    rv = load_reviews()
    cards = "".join(
        f'<blockquote class="quote"><p>{e(r["text"])}</p><cite>{e(r["name"])}</cite><small>{e(r_meta(r["meta"], lang))} · {e(r_date(r["date"], lang))}</small></blockquote>'
        for r in rv)
    themes = "".join(f"<li>{e(x)}</li>" for x in t["themes"])
    main = f"""{B.hero("Airbnb", e(t["h1"]))}<main>
<section style="margin-top:28px"><p class="lead">{e(t["lead"])}</p>
<p><a class="btn ghost" href="{B.AIRBNB['kali']}" rel="noopener" target="_blank">{t["see"]} · Bahay Kali</a><a class="btn ghost" href="{B.AIRBNB['lia']}" rel="noopener" target="_blank">{t["see"]} · Bahay Lia</a></p></section>
<section><h2>{e(t["themes_h"])}</h2><ul class="feat" style="grid-template-columns:1fr">{themes}</ul></section>
<section><div class="grid" style="columns:2 360px">{cards}</div></section>
<section>{B.cta(lang)}</section></main>"""
    other = B.NEWPATH["reviews"]["es" if lang == "en" else "en"]
    page(lang, "reviews", t["title"], t["desc"], [], main, other)

def getting_page(lang):
    t = GETTING[lang]; u = B.UI[lang]
    secs = "".join(f"<section><h2>{e(h)}</h2><p>{e(x)}</p></section>" for h, x in t["sections"])
    main = f"""{B.hero("El Nido · Palawan", e(t["h1"]))}<main>
<section style="margin-top:28px"><p class="lead">{e(t["lead"])}</p></section>
<section><iframe class="map" src="{MAP_EMBED}" title="{e(BOOK[lang]["map_title"])}" loading="lazy" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>
<p><a href="{MAP_LINK}" rel="noopener" target="_blank">{e(BOOK[lang]["map_open"])} →</a> · Plus Code: 5CQG+G3 El Nido, Palawan</p></section>{secs}
<section><p>{u["related"]}: <a href="{B.prefix(lang)}/faq/">{u["faq"]}</a> · <a href="{B.prefix(lang)}/el-nido/">{u["around"]}</a> · <a href="{B.np_("reviews", lang)}">{u["reviews"]}</a></p>{B.cta(lang)}</section></main>"""
    other = B.NEWPATH["getting"]["es" if lang == "en" else "en"]
    page(lang, "getting", t["title"], t["desc"], [], main, other)


WHERE = {
    "en": {
        "h1": "Where to stay in El Nido", "title": "Where to stay in El Nido, Palawan · Private villas in nature | Kali Villas",
        "desc": "Where to stay in El Nido: in town or in nature? A guide, plus Kali Villas, two private villas in the jungle 14 minutes from El Nido Town and 5 minutes from Lio Beach.",
        "lead": "The best place to stay in El Nido depends on what you want: being able to walk to restaurants and tour offices, or waking up in quiet nature. Kali Villas is the second option: private villas in the jungle, 14 minutes from El Nido Town and 5 minutes from Lio Beach.",
        "sections": [
            ("Staying in El Nido Town", "Staying in town puts restaurants, shops and island hopping tour operators within walking distance. It is also the busiest and noisiest part of El Nido."),
            ("Staying outside town, in nature", "Outside town you trade walkability for quiet, space and privacy. You will want a scooter or a transfer to get around. This is where Kali Villas is."),
            ("Which villa", "Bahay Kali is a studio villa for couples, with a Queen bed, private garden and outdoor hammock. Bahay Lia is a one-bedroom villa with a separate bedroom, living room, indoor bathtub and a large covered terrace. Both have a kitchen, parking and Starlink WiFi."),
            ("Before you book anywhere in El Nido", "Check how far it is from town and from the beach, how you will get around, how the access road is in the rainy season and whether the WiFi is reliable if you need to work. We are happy to answer all of this for Kali Villas."),
        ],
        "why_h": "Why guests choose Kali Villas",
        "why": ["Private villas with their own garden, kitchen and terrace.",
                "Quiet and secluded, surrounded by nature.",
                "14 minutes from El Nido Town and 5 minutes from Lio Beach.",
                "Starlink high-speed WiFi, ideal for working remotely.",
                "Hosts who arrange scooters, transfers and restaurant delivery.",
                "Designed and built by the owners."],
        "faq": [("Is Kali Villas on the beach?", "No. Kali Villas is in the jungle, 5 minutes from Lio Beach and 14 minutes from El Nido Town."),
                ("Is Kali Villas in El Nido Town?", "No. It is 14 minutes from El Nido Town, in a quiet, private area surrounded by nature."),
                ("Do I need a scooter to stay at Kali Villas?", "It is not essential, but we recommend renting one to move around freely. We can arrange it for you.")],
    },
    "es": {
        "h1": "Dónde alojarse en El Nido", "title": "Dónde alojarse en El Nido, Palawan · Villas privadas en la naturaleza | Kali Villas",
        "desc": "Dónde quedarse en El Nido: ¿en el pueblo o en plena naturaleza? Guía y Kali Villas, dos villas privadas en la jungla a 14 minutos de El Nido Town y 5 de Lio Beach.",
        "lead": "El mejor sitio para alojarse en El Nido depende de lo que busques: poder ir andando a restaurantes y agencias de tours, o despertar en plena naturaleza y en silencio. Kali Villas es la segunda opción: villas privadas en la jungla, a 14 minutos de El Nido Town y a 5 de Lio Beach.",
        "sections": [
            ("Alojarse en El Nido Town", "Alojarse en el pueblo te deja restaurantes, tiendas y operadores de island hopping a pie. También es la zona más concurrida y ruidosa de El Nido."),
            ("Alojarse fuera del pueblo, en plena naturaleza", "Fuera del pueblo cambias comodidad a pie por tranquilidad, espacio e intimidad. Necesitarás una scooter o un traslado para moverte. Aquí es donde está Kali Villas."),
            ("Qué villa elegir", "Bahay Kali es una villa estudio para parejas, con cama Queen, jardín privado y hamaca exterior. Bahay Lia es una villa de un dormitorio con dormitorio independiente, salón, bañera interior y una gran terraza cubierta. Ambas tienen cocina, aparcamiento y WiFi Starlink."),
            ("Antes de reservar en cualquier sitio de El Nido", "Fíjate en lo lejos que queda del pueblo y de la playa, cómo te vas a mover, cómo está el camino de acceso en temporada de lluvias y si el WiFi es fiable si necesitas trabajar. Con Kali Villas te lo respondemos todo encantados."),
        ],
        "why_h": "Por qué eligen Kali Villas",
        "why": ["Villas privadas con jardín, cocina y terraza propios.",
                "Tranquilas y apartadas, rodeadas de naturaleza.",
                "A 14 minutos de El Nido Town y a 5 de Lio Beach.",
                "WiFi Starlink de alta velocidad, ideal para trabajar en remoto.",
                "Anfitriones que organizan scooter, traslados y delivery de restaurantes.",
                "Diseñadas y construidas por sus propietarios."],
        "faq": [("¿Está Kali Villas en la playa?", "No. Kali Villas está en la jungla, a 5 minutos de Lio Beach y a 14 minutos de El Nido Town."),
                ("¿Está Kali Villas en El Nido Town?", "No. Está a 14 minutos de El Nido Town, en una zona tranquila y privada rodeada de naturaleza."),
                ("¿Necesito scooter para alojarme en Kali Villas?", "No es imprescindible, pero recomendamos alquilar una para moverte con libertad. Podemos gestionártela.")],
    },
}

def where_page(lang):
    t = WHERE[lang]; u = B.UI[lang]
    secs = "".join(f"<section><h2>{e(h)}</h2><p>{e(x)}</p></section>" for h, x in t["sections"])
    why = "".join(f"<li>{e(x)}</li>" for x in t["why"])
    faq = "".join(f"<details{' open' if i == 0 else ''}><summary>{e(q)}</summary><p>{e(a)}</p></details>" for i, (q, a) in enumerate(t["faq"]))
    main = f"""{B.hero("El Nido · Palawan", e(t["h1"]))}<main>
<section><p class="lead">{e(t["lead"])}</p></section>{secs}
<section><h2>{e(t["why_h"])}</h2><ul class="feat">{why}</ul></section>
<section><h2>{u["faq"]}</h2>{faq}</section>
<section><p><a href="{B.prefix(lang)}/villas/bahay-kali/">Bahay Kali</a> · <a href="{B.prefix(lang)}/villas/bahay-lia/">Bahay Lia</a> · <a href="{B.np_("getting", lang)}">{u["getting"]}</a> · <a href="{B.prefix(lang)}/el-nido/">{u["around"]}</a></p>{B.cta(lang)}</section></main>"""
    extra = [{"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in t["faq"]]}]
    other = B.NEWPATH["where"]["es" if lang == "en" else "en"]
    page(lang, "where", t["title"], t["desc"], extra, main, other)


MAP_EMBED = "https://www.google.com/maps/embed?pb=!1m18!1m12!1m3!1d3913.9841920708895!2d119.42258597629036!3d11.188805188986464!2m3!1f0!2f0!3f0!3m2!1i1024!2i768!4f13.1!3m3!1m2!1s0x33b6ff73c07eb1d5%3A0x7615654aa059a073!2sKali%20Villas!5e0!3m2!1ses!2ses!4v1798074341756!5m2!1ses!2ses"
MAP_LINK = "https://maps.app.goo.gl/3ihm9UseoC2nCxtX9"
LAT, LNG = 11.188805, 119.422586

BOOK_CSS = """<style>
.bk-steps{list-style:none;padding:0;margin:28px 0 0;display:flex;flex-wrap:wrap;gap:10px 28px;counter-reset:s}
.bk-steps li{counter-increment:s;display:flex;align-items:center;gap:12px;font-size:14px;color:#4A4A3E;max-width:300px}
.bk-steps li:before{content:counter(s);flex:none;width:30px;height:30px;border-radius:50%;background:#A24E2C;color:#EDE6D6;font-weight:700;font-size:13px;display:flex;align-items:center;justify-content:center}
.bk-wrap{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:clamp(20px,3vw,44px);align-items:start;margin-top:40px}
@media(max-width:940px){.bk-wrap{grid-template-columns:1fr}}
.bk-side{position:sticky;top:96px;display:grid;gap:16px}@media(max-width:940px){.bk-side{position:static}}
.bk-card{background:#FBF8F1;border:1px solid rgba(35,34,25,.08);border-radius:22px;padding:clamp(20px,2.6vw,32px);box-shadow:0 18px 50px -28px rgba(46,30,20,.35)}
.bk-card h2{font-size:clamp(26px,2.4vw,34px);margin:0 0 18px;font-weight:400}
.bk-villas{display:grid;grid-template-columns:1fr 1fr;gap:14px;margin-bottom:28px}@media(max-width:560px){.bk-villas{grid-template-columns:1fr}}
.bk-villa{appearance:none;text-align:left;font:inherit;cursor:pointer;background:#fff;border:1.5px solid rgba(35,34,25,.1);border-radius:18px;padding:0;overflow:hidden;color:#232219;transition:transform .2s,box-shadow .2s,border-color .2s}
.bk-villa:hover{transform:translateY(-2px);box-shadow:0 14px 30px -18px rgba(46,30,20,.5)}
.bk-villa .ph{display:block;position:relative;aspect-ratio:16/10;background:#6E3D28 center/cover no-repeat}
.bk-villa .chk{position:absolute;top:10px;right:10px;width:28px;height:28px;border-radius:50%;background:#A24E2C;color:#EDE6D6;font-style:normal;font-size:14px;display:none;align-items:center;justify-content:center}
.bk-villa .tx{display:flex;flex-direction:column;gap:3px;padding:14px 16px 16px}
.bk-villa strong{font:500 28px/1 'Cormorant Garamond',serif}
.bk-villa small{font-size:11px;letter-spacing:.14em;text-transform:uppercase;color:#6E3D28;font-weight:700}
.bk-villa .pr{font-size:14px;color:#4A4A3E;margin-top:8px}.bk-villa .pr b{font:500 24px 'Cormorant Garamond',serif;color:#232219}
.bk-villa .pr s{opacity:.5;font-size:13px}.bk-villa .dc{font-size:12px;color:#2d6a3e;font-weight:700}
.bk-villa.on{border-color:#A24E2C;box-shadow:0 0 0 3px rgba(162,78,44,.16)}.bk-villa.on .chk{display:flex}
.bk-nav{display:flex;justify-content:space-between;margin-bottom:-34px;position:relative;z-index:1}
.bk-nav button{appearance:none;border:1px solid rgba(35,34,25,.16);background:#fff;border-radius:50%;width:38px;height:38px;cursor:pointer;font-size:16px;color:#232219}.bk-nav button:hover:not(:disabled){background:#EAD6C4}.bk-nav button:disabled{opacity:.3;cursor:default}
.bk-months{display:grid;grid-template-columns:1fr 1fr;gap:28px}@media(max-width:700px){.bk-months{grid-template-columns:1fr}.bk-months .bk-month+.bk-month{display:none}}
.bk-month h3{font:500 24px/1 'Cormorant Garamond',serif;text-transform:capitalize;margin:0 0 14px;text-align:center;height:38px;display:flex;align-items:center;justify-content:center}
.bk-grid{display:grid;grid-template-columns:repeat(7,1fr);gap:3px 0}.bk-dow{font-size:10px;letter-spacing:.1em;text-transform:uppercase;color:#6A6A5C;text-align:center;padding:4px 0 8px;font-weight:700}
.bk-day{appearance:none;border:0;background:none;font:inherit;font-size:14px;font-weight:600;aspect-ratio:1;border-radius:50%;cursor:pointer;color:#232219;position:relative}
.bk-day:hover:not(:disabled):not(.start):not(.end){background:#EAD6C4}.bk-day:disabled{cursor:default;font-weight:400;color:rgba(35,34,25,.25)}
.bk-day.busy:disabled{background:repeating-linear-gradient(135deg,transparent 0 4px,rgba(35,34,25,.07) 4px 5px);border-radius:8px;color:rgba(35,34,25,.35);text-decoration:line-through}
.bk-day.mid{background:#EAD6C4;border-radius:0}.bk-day.start{background:#A24E2C;color:#EDE6D6;border-radius:50% 0 0 50%}.bk-day.end{background:#A24E2C;color:#EDE6D6;border-radius:0 50% 50% 0}.bk-day.start:not(.mid):last-child{border-radius:50%}
.bk-legend{font-size:12px;color:#6A6A5C;margin:18px 0 0;display:flex;gap:18px;align-items:center;flex-wrap:wrap;max-width:none}.sw{display:inline-block;width:12px;height:12px;border-radius:50%;margin-right:6px;vertical-align:-1px}.sw.sel{background:#A24E2C}.sw.busy{background:rgba(35,34,25,.2)}
.bk-muted{color:#6A6A5C;margin:0}.bk-warn{color:#b3261e;font-size:14px;margin:10px 0 0}
.bk-when{display:flex;flex-direction:column;gap:2px;margin:0 0 16px;font:400 22px/1.2 'Cormorant Garamond',serif;color:#232219;max-width:none}.bk-when strong{font-weight:500}.bk-when span{font:600 11px 'Manrope',sans-serif;letter-spacing:.16em;text-transform:uppercase;color:#6E3D28}
.bk-dl{display:grid;grid-template-columns:1fr auto;gap:10px 16px;margin:0;font-size:15px;padding-top:14px;border-top:1px solid rgba(35,34,25,.1)}.bk-dl dt{color:#4A4A3E}.bk-dl dd{margin:0;text-align:right}
.bk-dl .disc{color:#2d6a3e;font-weight:700}.bk-dl .tot{font-weight:700;color:#232219;padding-top:12px;border-top:1px solid rgba(35,34,25,.1);font-size:17px}.bk-dl dd.tot{font:500 30px/1 'Cormorant Garamond',serif}
.bk-pay{display:grid;grid-template-columns:1fr 1fr;gap:10px;margin-top:16px}.bk-pay div{background:#EDE6D6;border-radius:14px;padding:12px 14px;display:flex;flex-direction:column;gap:2px}.bk-pay span{font-size:11px;letter-spacing:.1em;text-transform:uppercase;color:#6E3D28;font-weight:700}.bk-pay b{font:500 24px 'Cormorant Garamond',serif}
.bk-form{display:grid;gap:12px}.bk-form label{display:grid;gap:5px;font-size:11px;letter-spacing:.12em;text-transform:uppercase;font-weight:700;color:#6E3D28;min-width:0}
.bk-form input,.bk-form select,.bk-form textarea{width:100%;box-sizing:border-box;min-width:0;font:inherit;font-size:15px;letter-spacing:0;text-transform:none;font-weight:400;color:#232219;background:#fff;border:1.5px solid rgba(35,34,25,.12);border-radius:12px;padding:13px 14px}
.bk-form input:focus,.bk-form select:focus,.bk-form textarea:focus{outline:none;border-color:#A24E2C;box-shadow:0 0 0 3px rgba(162,78,44,.14)}
.bk-form .row{display:grid;grid-template-columns:1fr 1fr;gap:12px;min-width:0}@media(max-width:520px){.bk-form .row{grid-template-columns:1fr}}
.bk-form button.btn{border:0;cursor:pointer;font-family:inherit;margin:4px 0 0;padding:19px 34px}.bk-form button.btn:disabled{opacity:.4;cursor:default}
.bk-fine{font-size:12px;color:#6A6A5C;margin:0;max-width:none}.bk-msg{font-size:14px;margin:4px 0 0;max-width:none}.bk-msg.ok{color:#2d6a3e;font-weight:600}.bk-msg.err{color:#b3261e}
.hp{position:absolute;left:-9999px;opacity:0}
.map{border:0;width:100%;height:380px;border-radius:18px;display:block}
</style>"""

BOOK = {
    "en": {
        "h1": "Book direct and save 10%",
        "title": "Book direct · 10% off Airbnb prices | Kali Villas, El Nido",
        "desc": "Book Bahay Kali or Bahay Lia directly with us and save 10% on the Airbnb nightly rate. Check availability, get your price and send your request.",
        "lead": "Choose your villa and dates. Direct bookings are 10% below the Airbnb nightly rate. We confirm availability personally, send you the payment details, and you pay half to secure the stay and the rest when you arrive.",
        "steps": ["Send your request with the dates you want.", "We confirm availability and send you the payment details (PayPal or bank transfer).", "Pay 50% to secure your stay. Pay the rest when you arrive at the villa."],
        "h_villa": "1 · Choose your villa and dates", "h_sum": "2 · Your stay", "h_form": "3 · Your details",
        "name": "Name", "email": "Email", "wa": "WhatsApp (optional)", "guests": "Guests", "msg": "Anything we should know? (optional)",
        "send": "Send booking request", "wa_alt": "Prefer WhatsApp? Message us",
        "fine": "This is a request, not an instant booking: we confirm availability and the final price before you pay anything. We only use your details to reply to you.",
        "loading": "Loading calendar…", "nojs": "This page needs JavaScript to show the calendar. You can book by WhatsApp instead.",
        "map_h": "Where we are", "map_open": "Open in Google Maps", "map_title": "Map of Kali Villas, El Nido",
        "i": {
            "type_kali": "Studio villa · 2 guests", "type_lia": "One-bedroom villa · 2 guests", "night_word": "night", "then_direct": "−{d}% booking direct", "disc_label": "Direct booking discount ({d}%)", "dow": ["Mo", "Tu", "We", "Th", "Fr", "Sa", "Su"],
            "pick_villa": "Choose a villa to see availability.", "prev": "Previous month", "next": "Next month",
            "legend_sel": "Your dates", "legend_busy": "Not available", "range_busy": "Those dates include nights that are not available. Please choose other dates.",
            "pick_out": "Check-in {d}. Now choose your check-out date.", "pick_dates": "Choose your check-in and check-out dates in the calendar.",
            "dates": "Dates", "night": "{n} night", "nights": "{n} nights", "direct_total": "Total",
            "you_save": "You save {s}", "deposit": "To pay now (50%)", "on_arrival": "To pay on arrival",
            "wa_full": "Hi! I'd like to book {v} from {a} to {b} for {g} guest(s).", "wa_villa": "Hi! I'd like to book {v}.", "wa_any": "Hi! I'd like to book a villa.",
            "sending": "Sending…", "send": "Send booking request", "ok": "Thank you! We received your request and will reply personally, usually within a day, to confirm availability and send the payment details.",
            "err": "We could not send your request. Please try again or message us on WhatsApp.", "load_err": "We could not load the calendar. Please message us on WhatsApp to book.",
        },
    },
    "es": {
        "h1": "Reserva directa y ahorra un 10 %",
        "title": "Reserva directa · 10 % menos que en Airbnb | Kali Villas, El Nido",
        "desc": "Reserva Bahay Kali o Bahay Lia directamente con nosotros y ahorra un 10 % sobre el precio por noche de Airbnb. Consulta disponibilidad, calcula tu precio y envía tu solicitud.",
        "lead": "Elige tu villa y tus fechas. La reserva directa cuesta un 10 % menos que el precio por noche de Airbnb. Confirmamos la disponibilidad personalmente, te enviamos los datos de pago, y pagas la mitad para asegurar la estancia y el resto al llegar.",
        "steps": ["Envía tu solicitud con las fechas que quieres.", "Confirmamos la disponibilidad y te enviamos los datos de pago (PayPal o transferencia).", "Pagas el 50 % para asegurar tu estancia y el resto al llegar a la villa."],
        "h_villa": "1 · Elige tu villa y tus fechas", "h_sum": "2 · Tu estancia", "h_form": "3 · Tus datos",
        "name": "Nombre", "email": "Email", "wa": "WhatsApp (opcional)", "guests": "Huéspedes", "msg": "¿Algo que debamos saber? (opcional)",
        "send": "Enviar solicitud de reserva", "wa_alt": "¿Prefieres WhatsApp? Escríbenos",
        "fine": "Esto es una solicitud, no una reserva automática: confirmamos la disponibilidad y el precio final antes de que pagues nada. Solo usamos tus datos para responderte.",
        "loading": "Cargando calendario…", "nojs": "Esta página necesita JavaScript para mostrar el calendario. Puedes reservar por WhatsApp.",
        "map_h": "Dónde estamos", "map_open": "Abrir en Google Maps", "map_title": "Mapa de Kali Villas, El Nido",
        "i": {
            "type_kali": "Villa estudio · 2 huéspedes", "type_lia": "Villa de un dormitorio · 2 huéspedes", "night_word": "noche", "then_direct": "−{d}% reservando directo", "disc_label": "Descuento reserva directa ({d}%)", "dow": ["L", "M", "X", "J", "V", "S", "D"],
            "pick_villa": "Elige una villa para ver la disponibilidad.", "prev": "Mes anterior", "next": "Mes siguiente",
            "legend_sel": "Tus fechas", "legend_busy": "No disponible", "range_busy": "Esas fechas incluyen noches no disponibles. Elige otras fechas.",
            "pick_out": "Entrada el {d}. Ahora elige la fecha de salida.", "pick_dates": "Elige la fecha de entrada y de salida en el calendario.",
            "dates": "Fechas", "night": "{n} noche", "nights": "{n} noches", "direct_total": "Total",
            "you_save": "Ahorras {s}", "deposit": "A pagar ahora (50 %)", "on_arrival": "A pagar al llegar",
            "wa_full": "¡Hola! Me gustaría reservar {v} del {a} al {b} para {g} huésped(es).", "wa_villa": "¡Hola! Me gustaría reservar {v}.", "wa_any": "¡Hola! Me gustaría reservar una villa.",
            "sending": "Enviando…", "send": "Enviar solicitud de reserva", "ok": "¡Gracias! Hemos recibido tu solicitud y te responderemos personalmente, normalmente en un día, para confirmar la disponibilidad y enviarte los datos de pago.",
            "err": "No hemos podido enviar tu solicitud. Inténtalo de nuevo o escríbenos por WhatsApp.", "load_err": "No hemos podido cargar el calendario. Escríbenos por WhatsApp para reservar.",
        },
    },
}

def book_page(lang):
    t = BOOK[lang]
    steps = "".join(f"<li>{e(x)}</li>" for x in t["steps"])
    main = f"""{B.hero("Kali Villas · El Nido", e(t["h1"]))}<main>
<section><p class="lead">{e(t["lead"])}</p><ol class="bk-steps">{steps}</ol>
<p id="bk-loading" class="bk-muted" style="margin-top:28px">{e(t["loading"])}</p><noscript><p>{e(t["nojs"])} <a href="{B.WA}">WhatsApp</a></p></noscript></section>
<div id="bk-app" class="bk-wrap" hidden>
  <div class="bk-card"><h2>{e(t["h_villa"])}</h2><div id="bk-villas" class="bk-villas"></div><div id="bk-cal"></div></div>
  <div class="bk-side">
    <div class="bk-card"><h2>{e(t["h_sum"])}</h2><div id="bk-sum"></div></div>
    <form id="bk-form" class="bk-card bk-form" novalidate onsubmit="return false">
      <h2 style="margin:0 0 6px">{e(t["h_form"])}</h2>
      <label>{e(t["name"])}<input name="name" required autocomplete="name"></label>
      <div class="row"><label>{e(t["email"])}<input name="email" type="email" required autocomplete="email"></label><label>{e(t["wa"])}<input name="whatsapp" type="tel" autocomplete="tel"></label></div>
      <label>{e(t["guests"])}<select name="guests" id="bk-guests"><option>1</option><option selected>2</option></select></label>
      <label>{e(t["msg"])}<textarea name="message" rows="3"></textarea></label>
      <input class="hp" type="text" name="_gotcha" tabindex="-1" autocomplete="off" aria-hidden="true">
      <button class="btn" id="bk-send" type="submit" disabled>{e(t["send"])}</button>
      <a class="btn ghost" id="bk-wa" href="{B.WA}" rel="noopener" style="text-align:center">{e(t["wa_alt"])}</a>
      <p id="bk-result" class="bk-msg" role="status"></p>
      <p class="bk-fine">{e(t["fine"])}</p>
    </form>
  </div>
</div>
</main>"""
    scripts = f'<script>window.KV_LANG="{lang}";window.KV_I18N={json.dumps(t["i"], ensure_ascii=False)};</script><script src="/assets/booking.js" defer></script>'
    # el submit real lo gestiona booking.js; quitamos el return false cuando carga
    other = B.NEWPATH["book"]["es" if lang == "en" else "en"]
    page(lang, "book", t["title"], t["desc"], [], main, other, extra_head=BOOK_CSS, scripts=scripts)

# ---------- home ----------
def home_jsonld():
    faq = B.FAQ["en"]
    return {"@context": "https://schema.org", "@graph": [
        {"@type": "LodgingBusiness", "@id": SITE + "/#lodging", "name": "Kali Villas", "url": SITE + "/",
         "slogan": "Your hideaway hidden in the jungle",
         "description": "Two private Mediterranean-style villas hidden in the jungle of El Nido, Palawan. 5 min from Lio Beach, with Starlink WiFi, private garden and kitchen.",
         "image": [B.OG_IMAGE], "logo": SITE + "/icons/icon-512.png",
         "address": {"@type": "PostalAddress", "streetAddress": "5CQG+G3", "addressLocality": "El Nido", "addressRegion": "Palawan", "addressCountry": "PH"},
         "geo": {"@type": "GeoCoordinates", "latitude": LAT, "longitude": LNG}, "hasMap": MAP_LINK,
         "telephone": "+34685387928", "availableLanguage": ["English", "Spanish"], "numberOfRooms": 2,
         "contactPoint": {"@type": "ContactPoint", "contactType": "reservations", "telephone": "+34685387928", "url": B.WA, "availableLanguage": ["English", "Spanish"]},
         "founder": [{"@type": "Person", "name": "Elena"}, {"@type": "Person", "name": "Daniel"}],
         "amenityFeature": [{"@type": "LocationFeatureSpecification", "name": n, "value": True} for n in
                            ["Starlink WiFi", "Private parking", "Equipped kitchen", "Air conditioning", "Private garden", "Airport transfer on request", "Scooter rental", "Restaurant delivery"]],
         "sameAs": [B.IG, B.AIRBNB["kali"], B.AIRBNB["lia"]],
         "containsPlace": [{"@id": SITE + "/villas/bahay-kali/#villa"}, {"@id": SITE + "/villas/bahay-lia/#villa"}]},
        {"@type": "WebSite", "@id": SITE + "/#website", "url": SITE + "/", "name": "Kali Villas", "inLanguage": ["en", "es"], "publisher": {"@id": SITE + "/#lodging"}},
        {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]},
    ]}

def home_noscript():
    li = lambda items: "".join(f"<li>{e(x)}</li>" for x in items)
    v = B.VILLAS
    villas = "".join(
        f'<h3><a href="/villas/bahay-{k}/">{e(v[k]["name"])} · {e(v[k]["en"]["type"])}</a></h3><p>{e(v[k]["en"]["body"])}</p><ul>{li(v[k]["en"]["features"])}</ul>'
        for k in ("kali", "lia"))
    faq = "".join(f"<h3>{e(q)}</h3><p>{e(a)}</p>" for q, a in B.FAQ["en"])
    story = "".join(f"<p>{e(x)}</p>" for x in STORY["en"]["p"])
    return f'''<noscript>
<style>x-dc{{display:none}}</style>
<main style="font-family:system-ui,sans-serif;max-width:760px;margin:0 auto;padding:40px 20px;line-height:1.6;color:#232219">
<h1>Kali Villas · Private villas in El Nido, Palawan</h1>
<p>Kali Villas are two private villas with Mediterranean design hidden in the jungle of El Nido, Palawan, Philippines: Bahay Kali (studio villa for couples) and Bahay Lia (one-bedroom villa). They are 14 minutes from El Nido Town and 5 minutes from Lio Beach, with Starlink WiFi, private garden, equipped kitchen and parking.</p>
<h2>The villas</h2>{villas}
<h2>Our story</h2>{story}
<h2>Frequently asked questions</h2>{faq}
<h2>More</h2>
<ul>
<li><a href="/where-to-stay-in-el-nido/">Where to stay in El Nido</a></li>
<li><a href="/getting-here/">How to get to Kali Villas</a></li>
<li><a href="/el-nido/">Around El Nido</a></li>
<li><a href="/reviews/">Guest reviews</a></li>
<li><a href="/about/">Our story</a></li>
<li><a href="/faq/">FAQ</a></li>
<li><a href="/es/">Versión en español</a></li>
<li><a href="{B.WA}">Book on WhatsApp</a></li>
</ul>
</main>
</noscript>
'''

def patch_home():
    p = os.path.join(ROOT, "index.html")
    s = open(p, encoding="utf-8").read()
    # noscript (primero tras <body>)
    s, n1 = re.subn(r"<noscript>\n<style>x-dc\{display:none\}</style>.*?</noscript>\n", lambda m: home_noscript(), s, count=1, flags=re.S)
    # JSON-LD (el que contiene LodgingBusiness)
    s, n2 = re.subn(r'<script type="application/ld\+json">\{[^<]*"LodgingBusiness"[^<]*</script>',
                    lambda m: '<script type="application/ld+json">' + json.dumps(home_jsonld(), ensure_ascii=False) + "</script>", s, count=1)
    # footer nav
    new_nav = ('<nav aria-label="Kali Villas" style="display:flex;flex-wrap:wrap;gap:6px 18px">\n'
               '    <a href="/villas/bahay-kali/">Bahay Kali</a>\n    <a href="/villas/bahay-lia/">Bahay Lia</a>\n'
               '    <a href="/where-to-stay-in-el-nido/">Where to stay</a>\n    <a href="/getting-here/">Getting here</a>\n    <a href="/reviews/">Reviews</a>\n    <a href="/about/">Our story</a>\n'
               '    <a href="/el-nido/">El Nido</a>\n    <a href="/faq/">FAQ</a>\n    <a href="/es/" hreflang="es" lang="es">Español</a>\n  </nav>')
    s, n3 = re.subn(r'<nav aria-label="Kali Villas".*?</nav>', lambda m: new_nav, s, count=1, flags=re.S)
    assert (n1, n2, n3) == (1, 1, 1), (n1, n2, n3)
    open(p, "w", encoding="utf-8").write(s)

# ---------- llms ----------
def llms():
    v = B.VILLAS
    base = f"""# Kali Villas

> Two private villas with Mediterranean design hidden in the jungle of El Nido, Palawan, Philippines. 14 minutes from El Nido Town, 5 minutes from Lio Beach. Starlink WiFi, private garden, equipped kitchen, parking. A small family project: designed and built by Elena and Daniel. Direct booking via WhatsApp.

## Villas
- [Bahay Kali · Studio Villa]({SITE}/villas/bahay-kali/): private studio for couples. Queen bed, private garden, outdoor hammock, kitchen, terrace, self check-in.
- [Bahay Lia · One Bedroom Villa]({SITE}/villas/bahay-lia/): separate bedroom, living room, indoor bathtub, large covered terrace, private garden.

## Guides
- [Where to stay in El Nido]({SITE}/where-to-stay-in-el-nido/): in town or in nature, which villa to choose, what to check before booking.
- [How to get to Kali Villas]({SITE}/getting-here/): distances, scooter, transfers, food, good to know.
- [Around Kali Villas]({SITE}/el-nido/): island hopping tours A-D, Lio Beach, Nacpan, Duli, sunsets.
- [Guest reviews]({SITE}/reviews/): real reviews from Airbnb.
- [Our story]({SITE}/about/): who built Kali Villas and why.
- [FAQ]({SITE}/faq/): getting there, scooter, airport transfer, WiFi, delivery, pets.

## Contact
- WhatsApp: {B.WA}
- Instagram: {B.IG}
- Airbnb: {B.AIRBNB['kali']} (Bahay Kali), {B.AIRBNB['lia']} (Bahay Lia)

## Optional
- [Full content as one text file]({SITE}/llms-full.txt)
- [Versión en español]({SITE}/es/)
"""
    open(os.path.join(ROOT, "llms.txt"), "w", encoding="utf-8").write(base)

    out = ["# Kali Villas · full content", "", f"Source: {SITE}/ · Updated {TODAY}", "",
           "Kali Villas is two private villas with Mediterranean design in the jungle of El Nido, Palawan, Philippines. "
           "They are 14 minutes from El Nido Town and 5 minutes from Lio Beach.", ""]
    for k in ("kali", "lia"):
        t = v[k]["en"]
        out += [f"## {v[k]['name']} · {t['type']}", f"URL: {SITE}/villas/bahay-{k}/", t["tagline"], "", t["body"], ""]
        out += [f"- {a}: {b}" for a, b in t["facts"]] + [""]
        out += ["Includes: " + ", ".join(t["features"]), ""]
    out += ["## Where to stay in El Nido", f"URL: {SITE}/where-to-stay-in-el-nido/", WHERE["en"]["lead"], ""]
    out += [f"### {h}\n{x}\n" for h, x in WHERE["en"]["sections"]]
    out += ["## Getting here", f"URL: {SITE}/getting-here/", GETTING["en"]["lead"], ""]
    out += [f"### {h}\n{x}\n" for h, x in GETTING["en"]["sections"]]
    out += ["## Around Kali Villas", f"URL: {SITE}/el-nido/", ""]
    out += [f"- {t}: {n}. {d}" for t, n, d in B.AROUND["en"]] + [""]
    out += ["## Our story", f"URL: {SITE}/about/", ""] + STORY["en"]["p"] + [""]
    out += ["## FAQ", f"URL: {SITE}/faq/", ""]
    out += [f"**{q}**\n{a}\n" for q, a in B.FAQ["en"]]
    out += ["## Guest reviews (from Airbnb)", f"URL: {SITE}/reviews/", ""]
    for r in load_reviews():
        out += [f"> {r['text'].strip()}", f"> — {r['name']}, {r_meta(r['meta'], 'en')}, {r_date(r['date'], 'en')}", ""]
    out += ["## Contact", f"WhatsApp: {B.WA}", f"Instagram: {B.IG}", f"Airbnb Bahay Kali: {B.AIRBNB['kali']}", f"Airbnb Bahay Lia: {B.AIRBNB['lia']}", ""]
    open(os.path.join(ROOT, "llms-full.txt"), "w", encoding="utf-8").write("\n".join(out))

def not_found():
    body = f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Page not found · Kali Villas</title><meta name="robots" content="noindex"><style>{B.CSS}</style></head>
<body>{B.chrome_top("en", "/")}{B.hero("404", "Page not found")}<main><section><p class="lead">This page does not exist. Try one of these:</p>
<p><a href="/">Home</a> · <a href="/villas/bahay-kali/">Bahay Kali</a> · <a href="/villas/bahay-lia/">Bahay Lia</a> · <a href="/faq/">FAQ</a> · <a href="/es/">Español</a></p></section></main>{B.chrome_bottom("en")}</body></html>"""
    open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8").write(body)

def run():
    for lang in ("en", "es"):
        about_page(lang); reviews_page(lang); getting_page(lang); where_page(lang); book_page(lang)
    for key in ("about", "reviews", "getting", "where", "book"):
        B.EXTRA.append({"en": B.NEWPATH[key]["en"], "es": "/es" + B.NEWPATH[key]["es"], "pri": "0.9" if key == "book" else "0.8" if key == "where" else ("0.7" if key != "about" else "0.5"), "freq": "monthly"})
    patch_home(); llms(); not_found()
