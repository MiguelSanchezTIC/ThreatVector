# Vorbereitung und kontinuierliche Verbesserung

[Inhalt](README.md) · [Zurück](17-faq-glossary.md) · [Weiter](19-network-layer.md)

[English](../en/18-preparedness.md) · [Deutsch](../de/18-preparedness.md) · [Tetun](../tet/18-preparedness.md)

## Vor einer Störung
- [ ] Kritische Dienste, Verantwortliche, Abhängigkeiten und tolerierbare Ausfallzeit erfassen.
- [ ] Abgedeckte Protokolle, Adressfamilien und IPs beim Provider bestätigen.
- [ ] Geschäftliche SLOs und gemessene technische Schwellen definieren.
- [ ] Private Notfallkontakte, Ticketzugriff, Statusseite und Out-of-Band-Verwaltung einrichten.
- [ ] Backup/Restore, Monitoring-Aufbewahrung, MFA, Updates und minimale Rechte sicherstellen.
- [ ] Rollback und Recovery in genehmigten Umgebungen testen; schriftlich dokumentieren.

## Tabletop-Übung
Ein Moderator stellt einen fiktiven Incident-Verlauf bereit. Das Team übt Auswirkungsbewertung, Provider-Anfragen, Freigabe einer Maßnahme, Nutzerupdates und Erholungskriterien. Kein Netzwerkverkehr wird erzeugt. Bei jeder Entscheidung fragen: Was ist bekannt, was unklar, wer ist zuständig und welche Nebenwirkungen sind vertretbar?

## Verbesserungszyklus
Provider-Abdeckung und Dienstinventar regelmäßig überprüfen, Kontakte nach Personalwechsel aktualisieren. Nach Vorfällen Erkennungs-, Eskalations- und Wiederherstellungsdauer, Verfügbarkeit und Fehlalarmschäden messen. Metriken für Verbesserungen, nicht für Schuldzuweisung nutzen. Aufgaben mit Verantwortlichen und Frist erfassen und Abschluss belegen.

Beispiel: „Hosting-Verantwortlicher bestätigt IPv6-Spielschutz und dokumentiert Eskalation im privaten Runbook.“ Messbares Abschlusskriterium sind datierte Providerantwort und geprüfter Inventareintrag.

Das Handbuch ist eine Grundlage, keine Zertifizierung oder Verfügbarkeitsgarantie. Architektur anhand tatsächlicher Verträge, Bedrohungen und Rahmenbedingungen bewerten.

## Quellen und Vertiefung

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — DDoS Protection for Spectrum](https://developers.cloudflare.com/spectrum/about/ddos-for-spectrum/)

---

[Inhalt](README.md) · [Zurück](17-faq-glossary.md) · [Weiter](19-network-layer.md)
