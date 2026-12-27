# Monitoring und Baselines

[Inhalt](README.md) · [Zurück](05-botnets-reflection.md) · [Weiter](07-diagnosis.md)

[English](../en/06-monitoring.md) · [Deutsch](../de/06-monitoring.md) · [Tetun](../tet/06-monitoring.md)

## Normalbetrieb erfassen
Repräsentative Werktage, Wochenenden und Spitzenzeiten getrennt messen. Abtastintervall, Leitungskapazität, Servergröße und Änderungen notieren. Für die zeitliche Zuordnung UTC verwenden. Einen Fünf-Minuten-Mittelwert nicht kommentarlos mit einer Sekundenspitze vergleichen.

| Metrik | Einheit | Interpretation |
|---|---|---|
| Ein-/ausgehender Durchsatz | bit/s | Nähe zur Leitungskapazität kann Überlastung bedeuten |
| Paketrate | Pakete/s | Verarbeitungsdruck auch bei moderatem Durchsatz |
| Drops und Verlust | Anzahl oder % | Gerät oder Pfad mit Verlusten lokalisieren |
| Aktive Sitzungen | Anzahl | Verbindungszustand und Worker |
| Anfragen | Anfragen/s | Anwendungsnachfrage |
| p95-Latenz | ms | 95 % der Werte liegen höchstens hier |
| HTTP 5xx | % | Serverfehler, nicht zwingend DDoS |
| CPU/RAM, Warteschlangen | %, Anzahl | Lokaler oder abhängiger Engpass |

Bei einem kumulativen Byte-Zähler: Differenz × 8 geteilt durch vergangene Sekunden ergibt bit/s. Bei Zähler-Reset das Intervall als ungültig markieren. Für Verlust- und Fehlerraten den Nenner definieren.

## Alarme
Standortspezifische Schwellen anhand von Historie und Kapazität bestimmen. Möglichst zwei unabhängige Signale korrelieren. Edge-Alarm von Auswirkung am Origin unterscheiden. Externe Erreichbarkeitschecks über genehmigte Monitoring-Standorte ergänzen. Fehlalarme nach legitimen Ereignissen prüfen und Schwellen mit dokumentiertem Rollback anpassen.

Siehe [Offline-CSV-Labor](13-offline-lab.md) für ein reproduzierbares Beispiel.

## Quellen und Vertiefung

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Linux kernel — Interface statistics](https://docs.kernel.org/networking/statistics.html)

---

[Inhalt](README.md) · [Zurück](05-botnets-reflection.md) · [Weiter](07-diagnosis.md)
