# Webschutz und Cloudflare

[Inhalt](README.md) · [Zurück](09-hosting-and-fivem.md) · [Weiter](11-host-and-home.md)

[English](../en/10-web-cloudflare.md) · [Deutsch](../de/10-web-cloudflare.md) · [Tetun](../tet/10-web-cloudflare.md)

## Architektur
Ein Reverse Proxy empfängt Anfragen und leitet ausgewählten Verkehr an den Origin. Ein CDN kann geeignete Inhalte aus dem Cache ausliefern; eine WAF bewertet Anfragen. Geschützt wird nur Verkehr, der diese Kontrollen tatsächlich durchläuft. Cloudflares gewöhnlicher HTTP-Reverse-Proxy und TCP-/UDP-Proxy-Produkte haben unterschiedliche Protokoll- und Tarifgrenzen. Vor Einsatz aktuelle Dokumentation prüfen.

## Bereitstellung
- [ ] Gewünschte DNS-Einträge erfassen und geschützte Webeinträge gegebenenfalls über den Proxy führen.
- [ ] Origin-TLS und Authentifizierung mit unterstützten Methoden konfigurieren.
- [ ] Origin-Zugriff auf erwartete vertrauenswürdige Proxy- oder Privatpfade beschränken; IPv4 und IPv6 prüfen.
- [ ] Geeignete öffentliche Inhalte cachen, private Seiten und Zugangsdaten nicht unbeabsichtigt cachen.
- [ ] Verwaltete Regeln prüfen und Rate-Limits anhand legitimen Verkehrs und Nutzerauswirkungen abstimmen.
- [ ] Login, Checkout, APIs und Monitoring von autorisierten Clients aus prüfen.
- [ ] Notfall-Rollback und Supportkontakte dokumentieren.

Edge-Sicherheitsdashboard zeigt mitigierten Verkehr; Origin-Logs zeigen verbleibende Belastung. Client-IP-Header nur von vertrauenswürdigen Proxys akzeptieren. Breite Länder-/ASN-Sperren nicht pauschal nutzen: legitime Nutzer können Netze, VPNs oder Mobilfunkgateways teilen. Spielprotokolle und Hoster-Schutz separat bestätigen.

## Quellen und Vertiefung

- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)
- [Cloudflare — DDoS Protection for Spectrum](https://developers.cloudflare.com/spectrum/about/ddos-for-spectrum/)
- [Cloudflare — Spectrum protocols per plan](https://developers.cloudflare.com/spectrum/protocols-per-plan/)

---

[Inhalt](README.md) · [Zurück](09-hosting-and-fivem.md) · [Weiter](11-host-and-home.md)
