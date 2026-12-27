# Botnetze, Spoofing und Reflexion

[Inhalt](README.md) · [Zurück](04-attack-taxonomy.md) · [Weiter](06-monitoring.md)

[English](../en/05-botnets-reflection.md) · [Deutsch](../de/05-botnets-reflection.md) · [Tetun](../tet/05-botnets-reflection.md)

Ein Botnetz besteht aus Geräten, die ohne Zustimmung der Eigentümer kontrolliert werden. Infizierte Computer, Router, Server oder schlecht gepflegte IoT-Geräte können beteiligt sein. Betreiber können Verkehr über viele Netze koordinieren. Nicht jeder verteilte Vorfall stammt von kompromittierten Geräten, und nicht jede auffällige IP gehört zu einem Angreifer.

## Reflexion und Quellvalidierung
IP-Quelladressen können unzuverlässig sein, wenn Netze ausgehenden Verkehr nicht ausreichend validieren. Bei Reflexion senden zwischengeschaltete Dienste Antworten an den scheinbaren Ursprung; Verstärkung beschreibt Fälle mit größerem Antwort- als Ausgangsverkehr. Sichtbarer Verkehr kann daher von unbeteiligten Dritten stammen. Dienstbetreiber sollten unnötige Exposition vermeiden, rekursive und administrative Dienste beschränken, Software aktualisieren und ungewöhnlichen ausgehenden Verkehr beobachten. Netzbetreiber können Quelladressvalidierung nach BCP 38 und ergänzenden Empfehlungen einsetzen.

## Eigene Geräte schützen
1. Werkspasswörter ersetzen und MFA für Verwaltungszugänge aktivieren.
2. Sicherheitsupdates installieren, nicht mehr unterstützte Systeme ablösen und unnötige Fernverwaltung abschalten.
3. IoT- und Verwaltungsgeräte segmentieren; Zugriff auf benötigte Funktionen beschränken.
4. Ungewöhnlichen ausgehenden Verkehr und Anmeldeänderungen untersuchen. Verdächtige Geräte isolieren und mit vertrauenswürdiger Firmware oder Images wiederherstellen.

Keine Vergeltung gegen beobachtete Quellen. Mit Provider oder zuständigem Abuse-Kontakt zusammenarbeiten und Beweise geschützt aufbewahren.

## Quellen und Vertiefung

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [RFC Editor — RFC 2827 (BCP 38)](https://www.rfc-editor.org/info/rfc2827/)

---

[Inhalt](README.md) · [Zurück](04-attack-taxonomy.md) · [Weiter](06-monitoring.md)
