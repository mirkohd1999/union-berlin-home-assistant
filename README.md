# Union Berlin für Home Assistant - BETA

Ein Heimspiel-Sensor für den 1. FC Union Berlin (Bundesliga). Kein API-Schlüssel erforderlich.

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

Datenquelle: OpenLigaDB, Aktualisierung alle 30 Minuten. Home Assistant sollte auf Europe/Berlin eingestellt sein. Bei API-Fehlern sind die Entitäten unverfügbar. Pokal- und Freundschaftsspiele sind nicht enthalten. Die Kontrolllampe ist nicht Bestandteil der Integration.

Version 1.0.0 – noch nicht in einer laufenden Home-Assistant-Instanz getestet.
