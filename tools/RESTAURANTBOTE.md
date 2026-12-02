# Neuer Restaurantbote: Ablauf

Leon kopiert nur das Bild des neuen Restaurantboten in den Chat (kommt meist von Christoph per Mail). Mehr braucht es nicht. Der Agent macht dann alles Folgende selbst und veröffentlicht direkt.

## Christians Vorgabe (gilt immer)

- Die Website ist **keine freie Werbefläche** fürs Restaurant. Es gibt keine eigenen Werbetexte, keine Aktions-Kacheln, keine Sonderbereiche und keine Neuigkeiten-Beiträge zum Boten.
- Die Angebote erscheinen **nur als Termine**, sachlich und kurz: Was, wann, Preis, wenn angegeben.
- Hinter „Mehr Informationen“ bei jedem Termin steht **nur das Originalbild des Boten**, sonst nichts.
- Inhalte nur so übernehmen, wie sie im Boten stehen. Nichts dazudichten, nichts ausschmücken.

## Schritte

1. **Bild ablegen und als aktuellen Boten setzen**
   `python tools/restaurantbote.py <Bilddatei> "Restaurantbote <Monate>"`, zum Beispiel `"Restaurantbote März bis Mai 2027"`.
   Danach liegt das Bild unter `public/bilder/restaurantbote-<Datum>.webp`. Die Restaurant-Seite zeigt es automatisch unter „Der aktuelle Restaurantbote“, weil das Skript `src/data/restaurantbote.json` aktualisiert.
2. **Termine eintragen** in `src/data/termine.json`, Kategorie `"restaurant"`. Jeder Eintrag bekommt `"bild"` (der Pfad aus Schritt 1) und `"bildtitel"` (der Titel aus Schritt 1).
   - Einzeltermin: `"datum"`. Zeitraum („ab 27.01.“, „im Dezember“): `"datum"` und `"bis"`. Endet ein „ab“-Angebot nicht, gilt es bis zum Ende des Zeitraums des Boten.
   - Uhrzeiten mit `"uhrzeit"` und `"ende"`. Kann man reservieren, kommen dazu `"link": "tel:+495922777613"` und `"linktext": "Platz reservieren: 05922 777613"`.
   - Wiederkehrendes, etwa das Frühstücksbuffet sonntags, steht unter `"wiederholung": {"wochentage": [0], "von": …, "bis": …}`. Sonntag ist 0. Urlaubszeiten sparst du aus, indem du zwei Einträge anlegst (vor und nach dem Urlaub).
   - Termine, die schon in `termine.json` stehen und im neuen Boten wieder vorkommen (zum Beispiel Silvester), bekommen das neue Bild statt eines doppelten Eintrags.
   - Reine Werbung ohne Datum wie „Gutscheine für jeden Anlass“ wird nicht eingetragen.
3. **Schließtage und Urlaub** aus dem Boten eintragen in `src/data/oeffnungszeiten.json` unter `restaurant.ausnahmen`, im Format `{"von": "JJJJ-MM-TT", "bis": "JJJJ-MM-TT", "zeit": "heute geschlossen"}`.
   An diesen Tagen zeigen Kopfleiste, Startseite und Fußzeile bei „Restaurant heute“ den Text aus `"zeit"`. Die Restaurant-Seite listet sie unter den Öffnungszeiten als „Abweichend“. Vergangene Einträge können stehen bleiben, sie werden nicht mehr angezeigt.
4. **Bauen, kurz prüfen, veröffentlichen**
   `timeout 170 node node_modules/astro/astro.js build`. Danach auf /restaurant/ und /termine/ prüfen, ob alle Termine da sind und „Mehr Informationen“ den neuen Boten öffnet. Dann committen und pushen; Cloudflare veröffentlicht von selbst.
5. **Leon kurz melden**: welche Termine eingetragen wurden und welche Schließtage. Alles, was im Boten unklar war, als Frage dazu.
