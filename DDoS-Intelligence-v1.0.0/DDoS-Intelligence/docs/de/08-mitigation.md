# Mitigation und resiliente Architektur

[Inhalt](README.md) · [Zurück](07-diagnosis.md) · [Weiter](09-hosting-and-fivem.md)

[English](../en/08-mitigation.md) · [Deutsch](../de/08-mitigation.md) · [Tetun](../tet/08-mitigation.md)

## Schutz nach Position
| Maßnahme | Position | Nutzen | Grenze |
|---|---|---|---|
| Upstream-Scrubbing | Providernetz | Filtert vor eigener Leitung | Abdeckung produktabhängig |
| CDN/Anycast-Edge | Verteiltes Netz | Liefert cachebare Inhalte nahe Nutzer aus | Nicht cachebarer oder direkter Verkehr erreicht ggf. Origin |
| WAF und Rate-Limits | Anwendungsebene | Reduziert auffällige Anfragen | Fehlalarme, kein universeller L3/L4-Schutz |
| Firewall | Host-/Netzgrenze | Beschränkt exponierte Dienste | Stellt keine volle Upstream-Leitung wieder her |
| Circuit Breaker, Queue-Limits | Anwendung | Begrenzt abhängige Überlastung | Kann gültige Anfragen abweisen |
| Redundanz DNS/Deployment | Infrastruktur | Reduziert einzelne Ausfallpunkte | Unabhängige Abhängigkeiten und Tests nötig |

## Umsetzung
Mit Inventar, Geschäftsauswirkung, Baseline und Providerkapazität beginnen. Änderungsberechtigung und Rollback definieren. Verwaltungszugriff minimieren, Abhängigkeiten isolieren und Backups pflegen. Rate-Limits wenn möglich zunächst beobachtend einsetzen, Auswirkungen prüfen und schrittweise aktivieren. Zugriff für Monitoring und Verwaltung erhalten.

Traffic-Shedding und Blackholing durch Provider sind letzte Optionen: Das Verwerfen von Verkehr kann Kollateralschäden begrenzen, aber einen Dienst unerreichbar machen. Routingänderungen nie unüberlegt anwenden. Mit Betreiber abstimmen und Folgen dokumentieren.

Schutz nach Architektur-, Provider-, DNS- oder Adressänderungen überprüfen und genehmigte Failover-Übungen durchführen.

## Quellen und Vertiefung

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

[Inhalt](README.md) · [Zurück](07-diagnosis.md) · [Weiter](09-hosting-and-fivem.md)
