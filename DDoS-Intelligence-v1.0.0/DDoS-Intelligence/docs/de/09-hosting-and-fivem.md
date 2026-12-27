# Dedicated Server, VPS und FiveM

[Inhalt](README.md) · [Zurück](08-mitigation.md) · [Weiter](10-web-cloudflare.md)

[English](../en/09-hosting-and-fivem.md) · [Deutsch](../de/09-hosting-and-fivem.md) · [Tetun](../tet/09-hosting-and-fivem.md)

## Den richtigen Schutz wählen
CPU, RAM und SSD bestimmen DDoS-Resilienz nicht allein. Eine dedizierte 1-Gbit/s-Leitung ersetzt keine vorgelagerte Mitigation. Beim Hoster nach Schutz für Spiel-TCP/UDP, IPv4 und IPv6, dauerhaftem oder ausgelöstem Filterbetrieb, verfügbaren Metriken und Notfallsupport fragen. Fehlalarme, Nullroutes, Nutzungsgrenzen und SLA klären.

## FiveM und Echtzeitspiele
Öffentlichen Spielendpunkt, Webportal, Verwaltung (txAdmin o. Ä.), SSH/RDP und Datenbank getrennt betrachten. Admin und Datenbank privat oder streng beschränkt betreiben. MFA nutzen, wo unterstützt. Genehmigten Out-of-Band-Verwaltungszugang vorhalten. Spielsoftware und Ressourcen aktualisieren; Änderungen vor Produktion testen.

Spielabbrüche, Tick-/Ressourcenperformance, Host-CPU sowie Provider-Paketrate und Bandbreite beobachten. Lag kann an einem Ressourcenskript oder der Datenbank liegen, nicht an DDoS. Gewöhnlicher HTTP-Proxy-Schutz für ein Webpanel schützt nicht automatisch beliebige Spielprotokolle.

| Oberfläche | Schutzziel |
|---|---|
| Öffentliches Spiel | Protokollkompatibler Upstream-Schutz |
| Webportal | HTTPS, CDN/WAF, Origin-Beschränkung |
| Adminpanel | Privater Zugang, MFA, Audit-Logs |
| Datenbank | Privates Netz, minimale Rechte, Backups |
| Verwaltung | Unabhängiger Zugang und getestete Wiederherstellung |

Endpunkte und Abhängigkeiten privat dokumentieren, nicht im öffentlichen Repository. Erlaubte Belastungstests schriftlich mit dem Hoster abstimmen.

## Quellen und Vertiefung

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — DDoS Protection for Spectrum](https://developers.cloudflare.com/spectrum/about/ddos-for-spectrum/)

---

[Inhalt](README.md) · [Zurück](08-mitigation.md) · [Weiter](10-web-cloudflare.md)
