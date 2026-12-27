# Incident-Vorlagen und Checklisten

[Inhalt](README.md) · [Zurück](13-offline-lab.md) · [Weiter](15-ethics-and-law.md)

[English](../en/14-templates.md) · [Deutsch](../de/14-templates.md) · [Tetun](../tet/14-templates.md)

## Incident-Protokoll
In ein privates Ticketsystem kopieren.
| Feld | Wert |
|---|---|
| Incident-ID / Schwere | [ID / SEV] |
| Erste Beobachtung (UTC) | [Zeit] |
| Eigener betroffener Dienst | [Dienst / Asset-ID] |
| Kundenauswirkung | [Symptome / Umfang] |
| Beweise | [private Links / Hashes] |
| Vermutete Ursache / Sicherheit | [Hypothese / unbekannt] |
| Koordinator / Providerticket | [Kontakt / ID] |
| Änderungen / Rollback | [Zeit / Entscheidung / Zuständiger] |
| Wiederherstellung | [Checks / Zeit] |
| Folgeaktion | [Aufgabe / Verantwortlicher / Frist] |

## Nachricht an den Provider
**Betreff:** Vermutete Verfügbarkeitsstörung – Bitte um Upstream-Untersuchung

Guten Tag, wir betreiben [Dienst / Kunden-ID]. Seit [UTC-Zeit] melden berechtigte Nutzer [Symptome]. Unsere Beobachtungen: [Durchsatz, Verlust, Fehler, Umfang]. Bitte prüfen Sie, ob Ihr Netz Überlastung oder Mitigationsereignisse beobachtet, beraten Sie uns zu verfügbaren Schutzmaßnahmen und teilen Sie uns die Ticketreferenz mit. Bereinigte Belege stellen wir über Ihren sicheren Supportkanal bereit. Vielen Dank.

## Öffentliche Statusmeldung
Wir untersuchen eine Verfügbarkeitsstörung von [öffentlicher Dienst]. Wir arbeiten mit unserem Infrastrukturprovider zusammen. Die Ursache ist noch nicht bestätigt. Nächstes Update: [Zeit / Zeitzone].

## Abschluss
- [ ] Unabhängige Verfügbarkeitschecks erfolgreich.
- [ ] Durchsatz, Verlust, Latenz und Fehler im erwarteten Bereich.
- [ ] Nutzer bestätigen Funktion; erneute Störungen überwachen.
- [ ] Temporäre Änderungen geprüft und zurückgenommen oder akzeptiert.
- [ ] Beweise privat gesichert und Verbesserungen zugewiesen.
- [ ] Gegebenenfalls sachliche Zusammenfassung ohne unbelegte Täterzuordnung veröffentlichen.

---

[Inhalt](README.md) · [Zurück](13-offline-lab.md) · [Weiter](15-ethics-and-law.md)
