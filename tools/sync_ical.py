#!/usr/bin/env python3
"""Lee los calendarios iCal de Airbnb (URLs en variables de entorno ICAL_KALI / ICAL_LIA),
los une con data/direct-bookings.json y escribe:
  - data/availability.json  (lo lee la página de reservas)
  - calendar/kali.ics y calendar/lia.ics  (reservas directas, para importar en Airbnb)
Solo usa la librería estándar. Si falla la descarga de un calendario, conserva el valor anterior."""
import datetime, json, os, re, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
VILLAS = {"kali": "ICAL_KALI", "lia": "ICAL_LIA"}

def fetch(url):
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (KaliVillasSync)"})
    with urllib.request.urlopen(req, timeout=30) as r:
        text = r.read().decode("utf-8", "replace")
    if "BEGIN:VCALENDAR" not in text:
        raise ValueError("respuesta sin VCALENDAR")
    return text

def to_date(v):
    m = re.search(r"(\d{4})(\d{2})(\d{2})", v)
    return datetime.date(int(m.group(1)), int(m.group(2)), int(m.group(3))) if m else None

def parse_ics(text):
    text = re.sub(r"\r?\n[ \t]", "", text)
    out, cur = [], None
    for line in text.splitlines():
        if line.startswith("BEGIN:VEVENT"):
            cur = {}
        elif line.startswith("END:VEVENT"):
            if cur and cur.get("s"):
                s = cur["s"]; e = cur.get("e") or s + datetime.timedelta(days=1)
                if e <= s: e = s + datetime.timedelta(days=1)
                out.append((s, e))
            cur = None
        elif cur is not None:
            k, _, v = line.partition(":")
            k = k.split(";")[0].upper()
            if k == "DTSTART": cur["s"] = to_date(v)
            elif k == "DTEND": cur["e"] = to_date(v)
    return out

def merge(ranges):
    ranges = sorted(ranges)
    out = []
    for s, e in ranges:
        if out and s <= out[-1][1]:
            out[-1] = (out[-1][0], max(out[-1][1], e))
        else:
            out.append((s, e))
    return out

def ser(ranges):
    return [{"start": s.isoformat(), "end": e.isoformat()} for s, e in ranges]

def deser(items):
    res = []
    for it in items or []:
        try:
            res.append((datetime.date.fromisoformat(it["start"]), datetime.date.fromisoformat(it["end"])))
        except Exception:
            print("  aviso: fecha no válida ignorada:", it, file=sys.stderr)
    return res

def write_if_changed(path, content):
    old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
    if old != content:
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, "w", encoding="utf-8", newline="").write(content)
        print("actualizado:", os.path.relpath(path, ROOT))

def ics_for(key, ranges):
    lines = ["BEGIN:VCALENDAR", "VERSION:2.0", "PRODID:-//Kali Villas//Reservas directas//ES", "CALSCALE:GREGORIAN", "METHOD:PUBLISH", f"X-WR-CALNAME:Kali Villas {key} (reservas directas)"]
    for s, e in ranges:
        lines += ["BEGIN:VEVENT", f"UID:direct-{key}-{s:%Y%m%d}-{e:%Y%m%d}@kalivillasph.com", f"DTSTAMP:{s:%Y%m%d}T000000Z",
                  f"DTSTART;VALUE=DATE:{s:%Y%m%d}", f"DTEND;VALUE=DATE:{e:%Y%m%d}", "SUMMARY:Reserved", "END:VEVENT"]
    lines.append("END:VCALENDAR")
    return "\r\n".join(lines) + "\r\n"

def main():
    avail_path = os.path.join(ROOT, "data", "availability.json")
    prev = json.load(open(avail_path, encoding="utf-8")) if os.path.exists(avail_path) else {"villas": {}}
    direct_all = json.load(open(os.path.join(ROOT, "data", "direct-bookings.json"), encoding="utf-8"))
    result, failed = {"villas": {}}, False
    for key, env in VILLAS.items():
        url = os.environ.get(env, "").strip()
        prev_air = (prev.get("villas", {}).get(key, {}) or {}).get("airbnb", [])
        airbnb = deser(prev_air)
        if url:
            try:
                airbnb = merge(parse_ics(fetch(url)))
                print(f"{key}: {len(airbnb)} bloques desde Airbnb")
            except Exception as ex:
                failed = True
                print(f"ERROR {key}: no se pudo leer el calendario de Airbnb ({ex.__class__.__name__}). Se conserva el anterior.", file=sys.stderr)
        else:
            print(f"{key}: falta el secreto {env}; se conserva el calendario anterior.", file=sys.stderr)
            failed = True
        direct = merge(deser(direct_all.get(key, [])))
        result["villas"][key] = {"airbnb": ser(airbnb), "direct": ser(direct), "blocked": ser(merge(airbnb + direct))}
        write_if_changed(os.path.join(ROOT, "calendar", f"{key}.ics"), ics_for(key, direct))
    write_if_changed(avail_path, json.dumps(result, indent=1) + "\n")
    sys.exit(1 if failed else 0)

if __name__ == "__main__":
    main()
