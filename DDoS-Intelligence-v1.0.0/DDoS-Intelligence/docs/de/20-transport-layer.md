# Vertiefung: Transport und Verbindungszustand

[Inhalt](README.md) · [Zurück](19-network-layer.md) · [Weiter](21-application-layer.md)

[English](../en/20-transport-layer.md) · [Deutsch](../de/20-transport-layer.md) · [Tetun](../tet/20-transport-layer.md)

TCP-Verbindungsverwaltung beansprucht Ressourcen bei Clients, Servern und Zwischenkomponenten. Bei Überlastung können unvollständige Sitzungen, Retransmits und Backlog-Indikatoren zunehmen. UDP hat keinen TCP-Handshake, Anwendungen und Sicherheitsgeräte können aber eigene Zustände pflegen.

| Beobachtung | Vor Entscheidung prüfen |
|---|---|
| Viele unvollständige TCP-Sitzungen | Edge-Zähler, Abschlussrate, legitime Erreichbarkeit |
| Etablierte Verbindungen steigen | Nutzerwachstum, Keep-Alive, Worker-Belegung |
| UDP-Drops steigen | Provider-Filterung, Leitung, Spiel-/Sprachdienst |
| Verbindungstabelle fast voll | Zustand Firewall/Load Balancer, normale Spitzen |

## Defensives Design
Unterstützten Verbindungsschutz und passend dimensionierte Queues einsetzen, keine undokumentierten Tuningwerte. Idle- und Request-Timeouts an Anforderungen anpassen. Unabhängige Workloads getrennt begrenzen, damit kein Dienst die komplette Zustandstabelle belegt. Firewall-Ressourcen überwachen und soweit möglich unabhängige Verwaltung vorhalten. Providerfilterung ist relevant, wenn Paketverarbeitung oder Leitung begrenzen.

Bei Zustandsvergleichen NAT, Load Balancer, Protokollunterschiede und Stichproben beachten. Ein Statuszähler allein beweist keine Angriffsabsicht.

## Quellen und Vertiefung

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

[Inhalt](README.md) · [Zurück](19-network-layer.md) · [Weiter](21-application-layer.md)
