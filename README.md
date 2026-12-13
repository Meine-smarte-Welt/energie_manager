🇩🇪 Deutsch · [🇬🇧 English](README.en.md) · [🇳🇱 Nederlands](README.nl.md)

[![YouTube abonnieren](https://img.shields.io/badge/YouTube-Abonnieren-FF0000?logo=youtube&logoColor=white)](https://www.youtube.com/@meinesmartewelt?sub_confirmation=1)
[![Facebook](https://img.shields.io/badge/Facebook-Folgen-1877F2?logo=facebook&logoColor=white)](https://www.facebook.com/meinesmartewelt)
[![Instagram](https://img.shields.io/badge/Instagram-Folgen-E4405F?logo=instagram&logoColor=white)](https://www.instagram.com/meinesmartewelt)
[![TikTok](https://img.shields.io/badge/TikTok-Folgen-000000?logo=tiktok&logoColor=white)](https://www.tiktok.com/@meinesmartewelt)
[![Blog](https://img.shields.io/badge/Blog-Lesen-3b6642)](https://meinesmartewelt.de)
[![Unterstützen](https://img.shields.io/badge/Unterst%C3%BCtzen-Linktree-ed8c2a)](https://meinesmartewelt.de/linktree)

# Energie Manager für Home Assistant

Eine Dashboard-Karte für Energiefluss, PV-Erzeugung mit Solcast-Vergleich, Speicher, Strompreis und Monatsverlauf. Alle Sensoren wählst du im grafischen Karten-Editor aus, ohne YAML.

> **Version 0.0.3.** Experimentelles ist jetzt immer aktiv und nur gekennzeichnet; die Schalter dafür entfallen. Weiterhin ungeprüft: die automatische Erkennung der Sensoren des Kostal Managers. Die Karte und die Rechenlogik sind mit simulierten Daten getestet, **nicht** an einer echten Anlage und nicht mit echten Solcast-Daten. Siehe [Bekannte Einschränkungen](#bekannte-einschränkungen) und [EXPERIMENTELL.md](EXPERIMENTELL.md). Rückmeldungen sind ausdrücklich erwünscht.

<p>
  <a href="https://my.home-assistant.io/redirect/hacs_repository/?owner=Meine-smarte-Welt&amp;repository=energie_manager&amp;category=integration"><img src="https://my.home-assistant.io/badges/hacs_repository.svg" alt="Repository in Home Assistant öffnen" height="32"></a>
</p>

## Funktionsumfang

- **Energiefluss** im Stil der Power Flow Card Plus: PV, Netz, Haus, Speicher und bis zu drei einzelne Verbraucher mit animierten Linien.
- **PV-Erzeugung:** Vergleich der Solcast-Prognose mit der tatsächlichen Erzeugung, für jede Himmelsrichtung einzeln (bis zu 4 Anlagen) und gesamt. Stundenverlauf, „Prognose bis jetzt“ und Abweichung in Prozent.
- **Speicher:** Ladestand, Leistung, Inhalt in kWh, geschätzte Zeit bis voll oder leer, geladen und entladen heute.
- **Strompreis:** aktueller Preis, Preisstufe, niedrigster/durchschnittlicher/höchster Preis, Kosten pro Stunde beim Netzbezug, Erlös pro Stunde bei Einspeisung. Funktioniert mit jedem Preissensor (zum Beispiel Tibber, aWATTar, Nord Pool).
- **Verlauf:** Monatswerte über 3 bis 36 Monate für PV, Bezug, Einspeisung, Verbrauch, Autarkie und Eigenverbrauch aus der Langzeitstatistik von Home Assistant.
- **Schnell geladen:** Die Karte zeigt zuerst nur den Energiefluss aus den Live-Werten. Die Daten einer Kategorie werden erst geladen, wenn du ihren Tab öffnest.
- Jede Kategorie ist im Editor einzeln ein- und ausschaltbar. Drei Sprachen (Deutsch, Englisch, Niederländisch). Versionsanzeige mit Update-Hinweis.

## Voraussetzungen

- Home Assistant ab 2025.6
- Recorder (Standard) für Tageswerte, PV-Stundenverlauf und Monatsverlauf
- Optional: Solcast PV Forecast ([BJReplay/ha-solcast-solar](https://github.com/BJReplay/ha-solcast-solar)) für die Prognose

## Installation

**HACS (empfohlen)**

1. HACS → Drei-Punkte-Menü → *Benutzerdefinierte Repositories*
2. `https://github.com/meine-smarte-welt/energie_manager` eintragen, Kategorie *Integration*
3. „Energie Manager“ installieren und Home Assistant neu starten

**Manuell**

1. Den Ordner `custom_components/energie_manager` in dein `config/custom_components/` kopieren
2. Home Assistant neu starten

## Einrichtung

1. *Einstellungen → Geräte & Dienste → Integration hinzufügen → Energie Manager*
2. Optionen bestätigen (Update-Prüfung, maximale Monate im Verlauf)
3. Die Karte wird automatisch als Lovelace-Ressource eingetragen. Im YAML-Modus trägst du sie selbst ein: URL `/energie_manager_files/energie-manager-card.js?v=0.0.3`, Typ *JavaScript-Modul*.
4. Dashboard bearbeiten → *Karte hinzufügen* → „Energie Manager“ → Sensoren im Editor auswählen
5. Nach einem Update einmal den Browser neu laden (Strg+F5)

## Die Karte

Alle Schlüssel stehen im Editor zur Verfügung. Beispiel (gekürzt, vollständig in [`examples/dashboard_karte.yaml`](examples/dashboard_karte.yaml)):

```yaml
type: custom:energie-manager-card
title: Energie
default_tab: flow
history_months: 12
grid_power: sensor.netz_leistung        # Bezug positiv, Einspeisung negativ
battery_power: sensor.speicher_leistung # Entladen positiv
battery_soc: sensor.speicher_ladestand
battery_capacity: 10
pv_count: 2
pv1_name: Süd
pv1_power: sensor.pv_sued_leistung
pv1_energy_today: sensor.pv_sued_energie_heute
pv1_forecast: sensor.solcast_pv_forecast_forecast_today
pv2_name: West
pv2_power: sensor.pv_west_leistung
pv2_energy_today: sensor.pv_west_energie_heute
pv2_forecast: sensor.solcast_pv_forecast_forecast_today
pv2_forecast_site: 1234_5678_9012_3456
energy_pv: sensor.pv_gesamt_energie
energy_import: sensor.netz_bezug_energie
energy_export: sensor.netz_einspeisung_energie
price_current: sensor.strompreis_aktuell
```

**Kategorien (Tabs):** `flow` (Energiefluss), `pv`, `battery`, `price`, `history`, `bridge` (Zahnrad: Einstellungen und Version). Jede hat einen Schalter `show_<kategorie>`; `default_tab` legt den Starttab fest. Mindestens eine Kategorie bleibt immer sichtbar.

**Wichtige Schlüssel**

| Gruppe | Schlüssel | Bedeutung |
|---|---|---|
| Energiefluss | `grid_power`, `grid_invert` | Netzleistung (Bezug positiv); Vorzeichen umkehren |
| | `grid_import_power`, `grid_export_power` | Alternative mit zwei getrennten Sensoren |
| | `home_power`, `pv_power` | Optional, sonst berechnet bzw. Summe der Anlagen |
| | `battery_power`, `battery_invert`, `battery_soc`, `battery_capacity` | Speicher (Entladen positiv), Ladestand, Kapazität in kWh |
| | `consumer1_name` … `consumer3_power` | Bis zu drei einzelne Verbraucher |
| PV | `pv_count` | Anzahl Anlagen (1 bis 4), zum Beispiel je Himmelsrichtung |
| | `pvN_name`, `pvN_power`, `pvN_energy_today` | Name, Leistung, Energie heute (setzt täglich zurück) |
| | `pvN_forecast`, `pvN_forecast_tomorrow`, `pvN_forecast_now` | Solcast: Prognose heute, morgen, Leistung jetzt |
| | `pvN_forecast_site` | Optional: Solcast-Site-ID, wenn Solcast die Anlagen als Attribute aufschlüsselt (Bindestriche als Unterstrich) |
| Zähler | `energy_pv`, `energy_import`, `energy_export`, `energy_home`, `energy_battery_charge`, `energy_battery_discharge` | Energiezähler in kWh mit state_class `total_increasing` für Tageswerte und Verlauf |
| Preis | `price_current`, `price_min`, `price_avg`, `price_max`, `price_level`, `feed_in_tariff`, `feed_in_tariff_fixed` | Preissensoren, Einspeisevergütung (Sensor oder fester Wert in €/kWh) |
| Darstellung | `title`, `show_title`, `zoom`, `show_stats`, `history_months`, `flow_threshold`, `read_only` | Titel, Zoom in %, Kennzahlen, Monate, Schwelle der Animation in W, nur lesen |

Leistungen werden in W, kW oder MW gelesen, Energien in Wh, kWh oder MWh. `read_only` blendet alle Bedienelemente zum Ändern aus.

## Automatische Erkennung (experimentell)

Wenn Du den [Kostal Manager](https://github.com/meine-smarte-welt/kostal_manager) nutzt, kann der Energie Manager leere Sensorfelder der Karte selbst füllen. Das ist **ungeprüft**, aber seit 0.0.3 **immer aktiv** und mit dem Badge „Experimentell“ gekennzeichnet (siehe [EXPERIMENTELL.md](EXPERIMENTELL.md)). Es gibt keinen Schalter mehr. Wer eigene Sensoren einträgt, behält sie: Ein Eintrag im Karten-Editor gewinnt immer.

**Rückmeldung:** Im Tab *Einstellungen* zeigt das Akkordeon „Automatische Erkennung“ die gefundene Zuordnung und das Badge. Mit dem grünen Haken meldest Du, dass es funktioniert, mit dem roten Kreuz einen Fehler. Danach verschwindet das Badge für diese Version.

**Was erkannt wird:**

| Schlüssel der Karte | Quelle |
|---|---|
| `pv_power` | Kostal Manager: Solarleistung (gewählte Strings) |
| `energy_pv` | Kostal Manager: Solarproduktion gesamt |
| `pv1_power`, `pv2_power`, … | Kostal-Integration: DC-Leistung der im Kostal Manager gewählten Strings, der Reihe nach. Der Batterie-Eingang bleibt außen vor. `pv_count` richtet sich nach der Anzahl der Strings. |
| `pv1_energy_today`, … | Kostal-Integration: Tagesertrag je String |
| `grid_power` | Kostal Manager: KSEM Netzleistung (nur wenn der experimentelle KSEM im Kostal Manager aktiv ist), sonst Kostal-Integration: Netzleistung |
| `energy_import`, `energy_export` | Kostal Manager: KSEM Zähler Bezug und Einspeisung (nur mit aktivem KSEM) |
| `home_power`, `battery_power`, `battery_soc` | Kostal-Integration |
| `energy_home`, `energy_battery_discharge` | Kostal-Integration: Hausverbrauch gesamt, Batterie entladen gesamt |

**Regeln:**

- Es werden nur **leere** Felder gefüllt. Was Du im Karten-Editor einträgst, hat immer Vorrang, auch `pv_count`.
- Die erkannten Sensoren werden nicht in die Karten-Konfiguration geschrieben. Sie gelten, solange die Funktion an ist, und sind in der Sensorliste mit „automatisch“ markiert.
- Gefunden wird über das Entitätsregister, nicht über Entity-IDs. Deaktivierte Sensoren werden übersprungen.
- Nicht erkannt werden Solcast-Sensoren, Strompreis, Speicherkapazität und Verbraucher. Netzbezug und Einspeisung als Zähler gibt es nur mit dem KSEM des Kostal Managers.

## Farben

Alle Farben sind pro Karte einstellbar (Editor-Bereich „Farben“ oder `color_*`). Leer bedeutet Theme-Standard. Erlaubt sind Hex, `rgb()`, `hsl()` und `var(--…)`; Ungültiges wird verworfen.

| Schlüssel | Bedeutung |
|---|---|
| `color_tab_active` | Aktiver Tab |
| `color_success` / `color_warning` / `color_error` / `color_info` | grün, orange, rot, blau (feste Bedeutung) |
| `color_row_icon` | Zeilensymbole aller Kategorien |
| `color_icon_<kategorie>` | Symbolfarbe einer Kategorie (`flow`, `pv`, `battery`, `price`, `history`, `bridge`) |
| `color_live_banner` | Banner „Lade …“ |
| `color_pv`, `color_grid_import`, `color_grid_export`, `color_battery`, `color_home`, `color_forecast` | Farben im Energiefluss und in den Diagrammen |

## Services

| Service | Wirkung |
|---|---|
| `energie_manager.check_update` | Fragt sofort bei GitHub nach der neuesten Version |
| `energie_manager.clear_cache` | Leert den Zwischenspeicher der Langzeitwerte |

Beide haben das optionale Feld `entry_id`.

## Ereignisse

Version 0.0.3 sendet keine Ereignisse.

## Sensoren

| Sensor | Bedeutung |
|---|---|
| Versions-Sensor (Diagnose), zum Beispiel `sensor.energie_manager_installierte_version` (die Entity-ID hängt von der Sprache bei der Einrichtung ab) | Installierte Version; Attribute: `latest_version`, `update_available`, `release_url`, `checked_at`, `check_failed` |

Die Messwerte (Leistung, Energie, Preis) liest die Karte direkt aus deinen Sensoren. Die Integration legt dafür keine eigenen Sensoren an.

## Versionsanzeige und Update-Hinweis

Die Version steht an drei Stellen: *Zahnrad → App-Version* in der Karte, oben im Karten-Editor und im Optionen-Dialog der Integration. Die Integration fragt beim Start und danach alle 12 Stunden `api.github.com/repos/meine-smarte-welt/energie_manager/releases/latest` ab (ersatzweise das höchste Tag). Bei einer neuen Version werden Akkordeon, Hinweis und das „↑“ am Zahnrad orange. Haben Karte und Integration unterschiedliche Versionen (alter Browser-Cache), erscheint ebenfalls ein Hinweis. Ist GitHub nicht erreichbar, steht dort „Prüfung nicht möglich“ und die Karte läuft normal weiter. Die Prüfung lässt sich in den Optionen abschalten.

## Einstellungen

*Geräte & Dienste → Energie Manager → Konfigurieren*

| Option | Bedeutung |
|---|---|
| Nach neuen Versionen auf GitHub suchen | An/aus |
| Maximale Monate für den Verlauf | 6 bis 60, begrenzt die Anfragen der Karte |

*Neu konfigurieren* über das Drei-Punkte-Menü des Eintrags öffnet dieselben Felder.

## Sicherheit

- Schreibende Aktionen (Update-Prüfung, Zwischenspeicher leeren) sind nur für Administratoren möglich; Eingaben werden im Backend geprüft.
- Die Langzeitabfrage nimmt nur Sensoren aus `sensor`, `input_number` und `number` an, höchstens 40 je Anfrage.
- Alle Texte in der Karte werden maskiert, Farbwerte laufen über eine Allowlist.
- Die einzige Netzwerkverbindung nach außen ist die Versionsabfrage bei GitHub (abschaltbar). Es werden keine Daten von dir übertragen.
- Zwei-Klick-Bestätigung beim Leeren des Zwischenspeichers.

## Rückmeldung und Datenschutz

- Rückmeldungen gehen an `https://feedback.meinesmartewelt.de/`. Gesendet wird **nur nach Deinem Klick** auf „Senden“ bzw. „Absenden“.
- Der grüne Haken sendet Projekt, Version, Funktionsschlüssel und die Home-Assistant-Version. Das Fenster zeigt vorher genau diese Angaben.
- Rotes Kreuz, „Rückmeldung geben“ und „Wunsch vorschlagen“ öffnen die Seite in einem Fenster. **Das Popup lädt erst nach einem Klick die Seite auf feedback.meinesmartewelt.de.** Dort kannst Du Text und Bilder hinzufügen.
- Es werden keine Namen, Entitäts-IDs, Adressen oder Protokolle automatisch mitgeschickt.
- Ob Du zu einer Funktion schon eine Rückmeldung gegeben hast, merkt sich Home Assistant in Deinen Benutzerdaten (`frontend/user_data`, Schlüssel `energie_manager_feedback`), nur für die aktuelle Version.
- Tickets und Hilfe: [meinesmartewelt.de/meine-tickets](https://meinesmartewelt.de/meine-tickets).

## Bekannte Einschränkungen

- **Ungeprüft an echter Hardware:** Version 0.0.3 wurde nicht an einer echten Anlage getestet. Getestet sind die Rechenlogik und die Karte mit simulierten Daten sowie der Import der Module gegen Home Assistant 2026.2.3. Nicht geprüft sind der Karten-Editor im echten Home-Assistant-Frontend, der automatische Lovelace-Eintrag und die Recorder-Abfragen mit echten Daten.
- **Automatische Erkennung (experimentell):** Nicht an einer echten Anlage und nicht zusammen mit einem laufenden Kostal Manager geprüft. Die Zuordnung der Kostal-Sensoren läuft über normalisierte Namen wie im Kostal Manager; ob das bei Deiner Installation und Sprache jeden Sensor trifft, ist ungeprüft. Das Vorzeichen von Netz- und Speicherleistung der Kostal-Integration ist ungeprüft; bei falscher Richtung hilft „Vorzeichen umkehren“ im Karten-Editor. Der Kostal Manager selbst ist ein Beta-Stand (1.0.0b1).
- **Solcast:** Das Datenformat (`detailedForecast`, `detailedHourly`, Attribute je Site) folgt der Dokumentation von ha-solcast-solar und ist nicht gegen eine echte Installation geprüft.
- **Tibber:** Der Entwickler nutzt Tibber nicht. Die Preisfunktion arbeitet mit beliebigen Sensoren, zeigt aber nur aktuelle Werte, keinen Preisverlauf.
- **Verlauf:** Benötigt Sensoren mit `state_class` (`total_increasing` für Zähler, `measurement` für Leistungen). Sensoren ohne Langzeitstatistik werden in der Karte genannt. Monatswerte gibt es für die Gesamtzähler, nicht je Himmelsrichtung.
- **Tagesenergie je Anlage** (`pvN_energy_today`) muss täglich auf null zurückgehen. Ein Zähler, der nie zurücksetzt, liefert falsche Tageswerte. Ohne diesen Sensor rechnet die Karte die Energie aus der Leistungsstatistik (5-Minuten-Mittelwerte) und zeigt sie als Näherung.
- „Prognose bis jetzt“ zählt nur abgeschlossene Solcast-Zeiträume (30 Minuten).
- Kein Filter, keine Suche und keine Ereignisse; das passt nicht zu einer Energie-Karte.

## Fehlerbehebung

| Problem | Lösung |
|---|---|
| Karte nicht in der Auswahl | Browser neu laden (Strg+F5); im YAML-Modus die Ressource manuell eintragen |
| Banner „Integration antwortet nicht“ | Integration einrichten und Home Assistant neu starten |
| „Keine Langzeitstatistik für …“ | Dem Sensor eine `state_class` geben (zum Beispiel über ein Template- oder Utility-Meter-Helfer) |
| PV-Prognosekurve leer | Am Prognose-Sensor fehlt das Attribut `detailedForecast`; bei Site-Aufschlüsselung `pvN_forecast_site` setzen |
| Vorzeichen vertauscht | `grid_invert` oder `battery_invert` einschalten |
| Fehlerhinweise im Log | Protokoll unter `custom_components.energie_manager` prüfen |

## Versionshistorie

- **0.0.3:** Experimentelles ist immer aktiv und nur gekennzeichnet (Badge „Experimentell“ mit grünem Haken und rotem Kreuz, Rückmeldung an feedback.meinesmartewelt.de nur nach Klick, Liste im Tab Einstellungen). Entfallen sind die Optionen „Experimentelle Funktionen anzeigen“ und „Experimentell: Sensoren des Kostal Managers automatisch erkennen“, der Kartenschlüssel `show_experimental` und die Editor-Gruppe „Experimentell“; gespeicherte Werte werden ignoriert. Neu: Abschnitt „Meine smarte Welt“ in den Einstellungen, Abo- und Linktree-Hinweis in den Dialogen, Schaltflächen oben in der README.
- **0.0.2:** Neu: experimentelle automatische Erkennung der Sensoren des Kostal Managers (Optionen „Experimentelle Funktionen anzeigen“ und „Experimentell: Sensoren des Kostal Managers automatisch erkennen“, im Karten-Editor die Gruppe „Experimentell“, im Tab Einstellungen die Akkordeons „Automatische Erkennung“ und „Experimentelle Funktionen“). Behoben: Die PV-Gesamtleistung (`pv_power`) fehlte in der Sensorliste und in der Zählung des Status-Akkordeons.
- **0.0.1:** Erste Veröffentlichung.

## Datei-Integrität

Jede `.py`, `.js` und `.yaml` trägt in der ersten Zeile einen SHA-256-Hash des Inhalts ab Zeile 2. Prüfen: `tail -n +2 datei.py | sha256sum`. Für JSON-Dateien (ohne Kommentare) gelten diese Hashes über die komplette Datei:

| Datei | SHA-256 (komplette Datei) |
|---|---|
| `hacs.json` | `7e6bd5e1470416ea5aa7754bc2de451c006812341445adae657e298f7ec5242b` |
| `custom_components/energie_manager/icons.json` | `4fe83cef322748803eb2069c89c027408330e6838dac3c05ee03022bf448fec4` |
| `custom_components/energie_manager/manifest.json` | `78e1fc68f6c3edc388d6a841b6405a8803e61e59d40638d69270daa174590e20` |
| `custom_components/energie_manager/strings.json` | `281ff5f48eefd37cd44b8665362fbbc8db0282eca11bdbe5c41086d52d4ab718` |
| `custom_components/energie_manager/translations/de.json` | `281ff5f48eefd37cd44b8665362fbbc8db0282eca11bdbe5c41086d52d4ab718` |
| `custom_components/energie_manager/translations/en.json` | `d86f002b198bd0e8cd6fb08ec6696f98b617b8978a24abb46b05967f2bc330a9` |
| `custom_components/energie_manager/translations/nl.json` | `08a3b0e83e0de98704967d65bad2a68a2b868325d508641f315d430cbb39d6e0` |

## Lizenz

[MIT](LICENSE)
