# Einführung in Denial of Service

[Inhalt](README.md) · [Weiter](02-network-fundamentals.md)

[English](../en/01-introduction.md) · [Deutsch](../de/01-introduction.md) · [Tetun](../tet/01-introduction.md)

Ein Dienst ist verfügbar, wenn berechtigte Nutzer ihre Aufgaben innerhalb akzeptabler Zeit- und Fehlergrenzen erledigen können. Denial of Service (DoS) bedeutet den Verlust oder die erhebliche Einschränkung dieser Verfügbarkeit. Distributed Denial of Service (DDoS) bezeichnet koordinierte Überlastung aus vielen Quellen. Dafür müssen weder Dateien gestohlen noch Administratorzugänge kompromittiert worden sein.

## Warum es funktioniert
Jede Komponente hat begrenzte Kapazität: Internetanbindung, Paketverarbeitung, Verbindungstabellen, Worker, Datenbanken und Abhängigkeiten. Ein Engpass kann Warteschlangen, Zeitüberschreitungen und Wiederholungsversuche auslösen. Sichtbar werden langsame Websites, Spielabbrüche, gestörte Telefonie oder ein unerreichbares Netz. Verteilte Angriffe können kompromittierte Geräte oder reflektierten Verkehr nutzen; die sichtbare Quelle beweist nicht, wer dahintersteht.

## Angriff oder Störung?
Ein Besucheransturm, Softwarefehler, Routingproblem, DNS-Ausfall oder Backup kann ähnliche Symptome hervorrufen. Erst untersuchen, dann bewerten. DDoS kann zudem als Ablenkung dienen; Anmeldungen und Integrität weiterhin überwachen.

## Inhalt dieses Handbuchs
- Architektur und Auswirkungen der häufigsten Angriffskategorien.
- Engpässe erkennen und mögliche Ursachen unterscheiden.
- Schutz für Heimnetze, Webanwendungen, Dedicated- und Gameserver.
- Provider-Koordination, Beweissicherung, Wiederherstellung und genehmigte Übungen.

Keine Angriffsprogramme, Zielsuche, Listen exponierter Reflektoren oder Umgehungsanleitungen. Alle Beispieldaten sind fiktiv; das Analysewerkzeug liest ausschließlich lokale CSV-Dateien.

## Quellen und Vertiefung

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

[Inhalt](README.md) · [Weiter](02-network-fundamentals.md)
