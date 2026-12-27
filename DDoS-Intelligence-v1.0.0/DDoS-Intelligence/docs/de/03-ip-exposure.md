# IP-Exposition und Privatsphäre

[Inhalt](README.md) · [Zurück](02-network-fundamentals.md) · [Weiter](04-attack-taxonomy.md)

[English](../en/03-ip-exposure.md) · [Deutsch](../de/03-ip-exposure.md) · [Tetun](../tet/03-ip-exposure.md)

Öffentliche Dienste brauchen erreichbare Adressen. Eine öffentliche IP ist kein Passwort und verrät für sich genommen weder die genaue Identität noch den exakten Aufenthaltsort einer Person. Direkter Zugang kann jedoch dazu führen, dass Verkehr am vorgesehenen Proxy vorbei das eigene Netz erreicht. Heimanschlüsse können wechselnde Adressen haben; Carrier-NAT erschwert die Zuordnung.

## Eigene Exposition erfassen
- DNS-Einträge eigener Zonen, Hosting-Panel, IPv4-/IPv6-Zuweisungen und Eingangsregeln überprüfen.
- Dokumentieren, welche Dienste absichtlich öffentlich, nur per Proxy oder ausschließlich im Verwaltungsnetz erreichbar sein sollen.
- P2P-Einstellungen, Screenshots, Logs und öffentliche Repositories auf unnötig veröffentlichte eigene Informationen prüfen.
- Prüfen, ob eine geschützte Anwendung zusätzlich direkt öffentlich erreichbar ist. Einschränkungen nur am eigenen Deployment oder mit Provider-Werkzeugen validieren.

Web-Origins möglichst hinter authentifizierten oder beschränkten Verbindungen betreiben. Bei einer veröffentlichten Origin-IP eine eventuelle Adressänderung mit dem Provider abstimmen und Monitoring sowie Freigaben anpassen. IP-Wechsel ohne Behebung der Ursache ist kein dauerhafter Schutz.

## Grenzen
Ein VPN kann für bestimmte Verbindungen die sichtbare Adresse ändern, schützt aber nicht automatisch einen bereits überlasteten Heimanschluss. Keine Anonymitätsgarantie. Niemals allein anhand einer IP eine Person identifizieren oder beschuldigen.

## Quellen und Vertiefung

- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)
- [Cloudflare — DDoS Protection for Spectrum](https://developers.cloudflare.com/spectrum/about/ddos-for-spectrum/)

---

[Inhalt](README.md) · [Zurück](02-network-fundamentals.md) · [Weiter](04-attack-taxonomy.md)
