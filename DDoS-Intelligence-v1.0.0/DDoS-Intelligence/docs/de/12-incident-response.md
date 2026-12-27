# Incident Response und Beweissicherung

[Inhalt](README.md) · [Zurück](11-host-and-home.md) · [Weiter](13-offline-lab.md)

[English](../en/12-incident-response.md) · [Deutsch](../de/12-incident-response.md) · [Tetun](../tet/12-incident-response.md)

## Während eines Vorfalls
1. Privates Incident-Ticket eröffnen, Koordinator benennen, erste Beobachtungszeit in UTC notieren.
2. Auswirkungen über Nutzer, Standorte und Dienste bestätigen. Providerstatus, Leitungsgraphen, Anwendungsfehler und letzte Änderungen sichern.
3. Notfallkanal des ISP/Hosters kontaktieren; eigene betroffene Assets und Symptome beschreiben, keine unbelegten Anschuldigungen.
4. Genehmigte Maßnahmen mit Provider und Verantwortlichen wählen. Jede Änderung, Zeit, Ergebnis und Rollback-Verantwortlichen notieren.
5. Nutzer über unabhängigen Statuskanal informieren. Keine internen IPs, Rohlogs oder vermeintlichen Täteridentitäten veröffentlichen.
6. Wiederherstellung mit externen Checks, Metriken und Nutzermeldungen bestätigen; temporäre Kontrollen bei Sicherheit schrittweise zurücknehmen.
7. Ursachenorientierte Nachbesprechung durchführen und Verbesserungen verfolgen.

## Integrität der Beweise
Originalexporte geschützt aufbewahren: UTC-Zeitzone, Erfassungszeit, Quelle, Bearbeiter und Incident-ID. Nur relevante Informationen nach geltenden Vorgaben sammeln. Hashes der Originaldateien getrennt speichern; Zugriff und Weitergabe chronologisch dokumentieren. Geteilte Kopien um personenbezogene Daten, Tokens, Cookies und interne Adressen bereinigen. Ein Hash bestätigt Dateiintegrität, nicht die Wahrheit einer Schlussfolgerung.

## Beispiel Schweregrade
SEV-1: kritischer Ausfall für viele Nutzer oder geschäfts-/sicherheitskritischer Schaden; Incident-Leitung aktivieren. SEV-2: erhebliche Einschränkung bei teilweise laufendem Dienst; Koordinator und Eskalation. SEV-3: begrenzter Umfang oder verdächtige Anomalie ohne erhebliche Auswirkung; beobachten und untersuchen. Definitionen der Organisation anpassen. Siehe [Vorlagen](14-templates.md).

## Quellen und Vertiefung

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)

---

[Inhalt](README.md) · [Zurück](11-host-and-home.md) · [Weiter](13-offline-lab.md)
