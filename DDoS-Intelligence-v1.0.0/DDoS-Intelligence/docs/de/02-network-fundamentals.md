# Netzwerkgrundlagen

[Inhalt](README.md) · [Zurück](01-introduction.md) · [Weiter](03-ip-exposure.md)

[English](../en/02-network-fundamentals.md) · [Deutsch](../de/02-network-fundamentals.md) · [Tetun](../tet/02-network-fundamentals.md)

## Der Weg zum Dienst
Eine IP-Adresse bezeichnet einen erreichbaren Netzendpunkt; DNS verknüpft Namen mit Einträgen; Routing bestimmt den Paketweg. IPv4 und IPv6 können unterschiedliche Routing- und Schutzregeln haben. Ein Port bezeichnet einen Transportdienst, keinen physischen Netzwerkanschluss.

| Ebene | Aufgabe | Betriebsindikatoren |
|---|---|---|
| L3 | IP und Routing | Auslastung, Paketverlust |
| L4 | TCP und UDP | Paketrate, Verbindungszustand, Wiederholungen |
| L7 | HTTP, Anwendungsprotokolle | Anfragerate, Latenz, Fehler |

TCP baut gewöhnlich eine Verbindung auf und bestätigt Daten. UDP überträgt einzelne Datagramme ohne TCP-Verbindungsverwaltung. Anwendungen können zusätzliche Zuverlässigkeit auf UDP aufbauen. TLS schützt Kommunikationsinhalte, erhöht aber nicht automatisch die Kapazität.

## Geschützter Pfad
```mermaid
flowchart LR
 U[Nutzer] --> E[Upstream-Schutz / Edge]
 E --> F[Origin-Firewall]
 F --> A[Anwendung]
 A --> D[Datenbank / Abhängigkeit]
 M[Monitoring] -. beobachtet .-> E
 M -. beobachtet .-> A
```

Für jeden Abschnitt Kapazität und Verantwortlichen bestimmen. Eine Firewall hinter einer bereits ausgelasteten Leitung kann die Erreichbarkeit nicht wiederherstellen, auch wenn sie alle unerwünschten Pakete verwirft. Provider-Edge und Origin messen unterschiedliche Verkehrsausschnitte.

## Quellen und Vertiefung

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

[Inhalt](README.md) · [Zurück](01-introduction.md) · [Weiter](03-ip-exposure.md)
