"""Neuer Restaurantbote: Bild ablegen und als „aktuellen Boten“ setzen.

Aufruf:  python tools/restaurantbote.py <Bilddatei> "<Titel, z. B. Restaurantbote Dezember 2026 bis Februar 2027>"

Was das Skript macht:
- speichert das Bild als public/bilder/restaurantbote-JJJJ-MM-TT.webp (Datum von heute, Breite höchstens 1400 px)
- trägt es in src/data/restaurantbote.json als aktuellen Boten ein (zeigt die Restaurant-Seite)
- gibt den Bildpfad aus, den die Termine in src/data/termine.json unter "bild" bekommen

Den Rest macht der Agent von Hand (Ablauf in tools/RESTAURANTBOTE.md):
Termine aus dem Boten in termine.json, Schließtage in oeffnungszeiten.json, bauen, pushen.
"""
import datetime, json, pathlib, sys
from PIL import Image

R = pathlib.Path(__file__).resolve().parent.parent
if len(sys.argv) < 3:
    raise SystemExit(__doc__)
quelle, titel = pathlib.Path(sys.argv[1]), sys.argv[2]
heute = datetime.date.today().isoformat()
ziel = R / 'public' / 'bilder' / f'restaurantbote-{heute}.webp'
im = Image.open(quelle).convert('RGB')
if im.width > 1400:
    im = im.resize((1400, round(im.height * 1400 / im.width)), Image.LANCZOS)
im.save(ziel, 'WEBP', quality=88, method=6)
pfad = f'/bilder/{ziel.name}'
daten = {
    'bild': pfad,
    'titel': titel,
    'alt': f'{titel} des Restaurants Termühlen mit allen Angeboten und Terminen',
    'stand': heute,
}
(R / 'src' / 'data' / 'restaurantbote.json').write_text(json.dumps(daten, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
print('Bild:', pfad, f'({im.width}x{im.height})')
print('Aktueller Bote gesetzt:', titel)
