# Vertiefung: Überlastung auf Netzwerkebene

[Inhalt](README.md) · [Zurück](18-preparedness.md) · [Weiter](20-transport-layer.md)

[English](../en/19-network-layer.md) · [Deutsch](../de/19-network-layer.md) · [Tetun](../tet/19-network-layer.md)

## Engpass verfolgen
Provider-Edge, Anschlussleitung, virtueller Switch, NIC oder Weiterleitungspfad können unabhängig Kapazitätsgrenzen erreichen. Paketverarbeitung kann selbst bei moderater Bitrate begrenzen. Interface-Zähler zeigen womöglich nur Verkehr nach Filtern statt des gesamten Eingangs. Provider- und Kundenmessungen im gleichen UTC-Fenster und Intervall vergleichen.

| Signal | Mögliche Interpretation |
|---|---|
| Provider-Eingang hoch, Origin niedrig | Upstream-Filter, Drops oder Pfadüberlastung |
| Hoher Verlust über mehrere Protokolle | Gemeinsamer Netzengpass |
| Host empfängt Verkehr, Anwendung stabil | Filterung möglicherweise wirksam; weiter beobachten |
| Nur ein Netz erreicht Dienst nicht | Peering-, Routing- oder Clientproblem |

## Legitime Kommunikation schützen
ICMP unterstützt Diagnostik und wesentliche Netzwerkfunktionen; pauschale Sperren können Fehler verursachen, besonders bei IPv6. Filter nach Protokollfunktion und geprüftem Bedarf gestalten. Monitoringzugriff erhalten und Mitigationsbericht des Providers anfordern, statt einem einzelnen Host-Zähler zu vertrauen.

Teilt Infrastruktur eine Leitung mit anderen Kunden, Routingänderungen vorher mit Provider abstimmen. Dokumentieren, ob eine Maßnahme die Erreichbarkeit erhält oder vorübergehend opfert.

## Quellen und Vertiefung

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Linux kernel — Interface statistics](https://docs.kernel.org/networking/statistics.html)

---

[Inhalt](README.md) · [Zurück](18-preparedness.md) · [Weiter](20-transport-layer.md)
