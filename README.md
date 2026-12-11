# Union Berlin für Home Assistant - BETA

> **Experimentelle Beta – in Vorbereitung. Noch nicht zur Installation freigegeben.**

Ein Heimspiel-Sensor für den 1. FC Union Berlin (Männer-Profis, alle von ESPN erfassten Wettbewerbe). Kein API-Schlüssel erforderlich.

## Installation über HACS
1. HACS öffnen → Menü ⋮ → Benutzerdefinierte Repositories.
2. `https://github.com/mirkohd1999/union-berlin-home-assistant` hinzufügen, Kategorie Integration.
3. Union Berlin herunterladen und Home Assistant neu starten.
4. Einstellungen → Geräte & Dienste → Integration hinzufügen → Union Berlin.

Alternativ den Ordner `custom_components/union_berlin` nach `/config/custom_components/` kopieren.

## Entitäten
- `binary_sensor.union_berlin_heimspiel`: An am gesamten Heimspieltag (Berliner Zeit).
- `sensor.union_berlin_naechstes_heimspiel`: Anpfiff des nächsten Heimspiels (am Spieltag weiterhin sichtbar).
- `sensor.union_berlin_gegner`: Gegner.

- `sensor.union_berlin_heimspiele`: Anzahl der anstehenden Heimspiele; Attribut `spiele` enthält Termine, Gegner, Wettbewerb und Stadion.

Datenquelle: ESPN (alle Wettbewerbe), Aktualisierung alle 30 Minuten. Bundesliga, DFB-Pokal, internationale Wettbewerbe und Freundschaftsspiele werden berücksichtigt, sofern ESPN sie führt. Nur als Heimspiele ausgewiesene Begegnungen der Männer-Profis, keine neutralen Spielorte. Abgesagte und verschobene Spiele werden ignoriert. Nicht erfasste Testspiele können fehlen. Bei API-Fehlern sind die Entitäten unverfügbar. Die Kontrolllampe ist nicht Bestandteil der Integration.

Version 1.1.0 – noch nicht in einer laufenden Home-Assistant-Instanz getestet.
