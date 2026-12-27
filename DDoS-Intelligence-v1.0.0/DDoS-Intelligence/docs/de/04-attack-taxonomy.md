# Angriffskategorien und Mechanismen

[Inhalt](README.md) · [Zurück](03-ip-exposure.md) · [Weiter](05-botnets-reflection.md)

[English](../en/04-attack-taxonomy.md) · [Deutsch](../de/04-attack-taxonomy.md) · [Tetun](../tet/04-attack-taxonomy.md)

DDoS-Kategorien beschreiben die erschöpfte Ressource, nicht jedes einzelne Paket. Ein Vorfall kann mehrere Kategorien kombinieren.

| Kategorie | Mechanismus | Beobachtung |
|---|---|---|
| Volumetrisch | Verkehr sättigt einen Pfad | Leitung nahe Kapazität, Verlust |
| Protokoll | Paket- oder Verbindungsverarbeitung erschöpft | Drops, unvollständige Sitzungen, volle Queues |
| Anwendung | Anfragen verbrauchen Anwendungsressourcen | Hohe Latenz, volle Worker, 5xx-Fehler |
| Multi-Vector | Mehrere Engpässe gleichzeitig | Netz- und Dienstmetriken verschlechtern sich |

## Häufige Beispiele
- **UDP-/ICMP-Flood:** ungewöhnlich starker Datagramm- oder Kontrollverkehr belastet Bandbreite und Verarbeitung. Legitimem UDP und ICMP kommt weiterhin Bedeutung zu, auch für Diagnostik und IPv6.
- **TCP-SYN-Flood:** der Verbindungsaufbau kann Zustand belegen; weniger Sitzungen werden abgeschlossen als erwartet. SYN-Schutz und vorgelagerte Filter helfen.
- **HTTP-Flood:** Anwendungsanfragen überlasten Worker, Caches oder Datenbanken, auch ohne Leitungssättigung.
- **Slow HTTP:** lange unvollständige oder ungewöhnlich langsame Anfragen belegen Ressourcen. Zeitlimits mit Rücksicht auf langsame legitime Clients konfigurieren.
- **Reflexion/Verstärkung:** Antworten zwischengeschalteter Dienste sammeln sich an einem anderen Endpunkt. Quellvalidierung und Upstream-Kapazität sind relevant.

Vom beobachteten Schaden ausgehen: Wo entstehen Verlust, Warteschlangen oder Zustandsaufbau? Nicht allein nach Zielport einordnen. Möglichst gezielte, getestete Maßnahmen wählen.

## Quellen und Vertiefung

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

[Inhalt](README.md) · [Zurück](03-ip-exposure.md) · [Weiter](05-botnets-reflection.md)
