# Vertiefung: Anwendungen und DNS-Verfügbarkeit

[Inhalt](README.md) · [Zurück](20-transport-layer.md)

[English](../en/21-application-layer.md) · [Deutsch](../de/21-application-layer.md) · [Tetun](../tet/21-application-layer.md)

Anwendungsdruck zeigt sich oft durch höhere Antwortlatenz, volle Worker-Pools, DB-Zeitüberschreitungen oder Fehlerwellen. Die Anwendung kann auch ohne große Verkehrsspitze Ressourcen verlieren. Beim DNS rekursive Auflösung, autoritativen DNS und nachgelagerte Clients getrennt betrachten; ein Auflösungsproblem lässt eine gesunde Website offline erscheinen.

## Schutz nach Komponente
| Komponente | Kontrolle | Verifikation |
|---|---|---|
| Edge | Verwaltete WAF, gezielte Limits | Legitime Nutzung funktioniert |
| Cache | Geeignete öffentliche Cache-Regeln | Keine privaten Daten zwischen Nutzern |
| Worker | Begrenzte Queues, faire Budgets | Antwort- und Abweisungsverhalten |
| Datenbank | Poolgrenzen, Indizes, Query-Monitoring | Weniger Wartezeit ohne fachliche Fehler |
| DNS | Resilienter autoritativer Dienst, Monitoring | Mehrere Standorte lösen korrekt auf |

Maximale Anfragegröße, Timeouts und Validierung an Anforderungen anpassen; wenn authentifizierte Identität verfügbar ist, sinnvoll pro Konto begrenzen. Auch legitime Client-Retries können eine Anwendung überlasten; unterstütztes exponentielles Backoff mit Jitter einsetzen. Rollouts überwachen und bei Regressionen zurückrollen.

Nicht allein anhand User-Agent oder Herkunftsland missbräuchliche Nutzer bestimmen. Anfrageergebnisse, legitime Muster und Folgen von Fehlalarmen überprüfen. Keine rohen URL-Parameter, Session-Tokens oder persönlichen Kennungen aus Logs veröffentlichen.

## Quellen und Vertiefung

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

[Inhalt](README.md) · [Zurück](20-transport-layer.md)
