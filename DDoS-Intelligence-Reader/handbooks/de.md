# DDoS Intelligence — Deutsch

[Repository](../README.md) · [English](en.md) · [Deutsch](de.md) · [Tetun](tet.md)

## Inhalt

1. [Einführung in Denial of Service](#chapter-01)
2. [Netzwerkgrundlagen](#chapter-02)
3. [IP-Exposition und Privatsphäre](#chapter-03)
4. [Angriffskategorien und Mechanismen](#chapter-04)
5. [Botnetze, Spoofing und Reflexion](#chapter-05)
6. [Monitoring und Baselines](#chapter-06)
7. [Verfügbarkeitsstörungen diagnostizieren](#chapter-07)
8. [Mitigation und resiliente Architektur](#chapter-08)
9. [Dedicated Server, VPS und FiveM](#chapter-09)
10. [Webschutz und Cloudflare](#chapter-10)
11. [Linux, Windows Server und Heimnetze](#chapter-11)
12. [Incident Response und Beweissicherung](#chapter-12)
13. [Offline-Labor zur Telemetrieanalyse](#chapter-13)
14. [Incident-Vorlagen und Checklisten](#chapter-14)
15. [Ethik, Autorisierung und Rechtsrahmen](#chapter-15)
16. [Fiktive Fallbeispiele](#chapter-16)
17. [FAQ und Glossar](#chapter-17)
18. [Vorbereitung und kontinuierliche Verbesserung](#chapter-18)
19. [Vertiefung: Überlastung auf Netzwerkebene](#chapter-19)
20. [Vertiefung: Transport und Verbindungszustand](#chapter-20)
21. [Vertiefung: Anwendungen und DNS-Verfügbarkeit](#chapter-21)

<a name="chapter-01"></a>

## 01. Einführung in Denial of Service

Ein Dienst ist verfügbar, wenn berechtigte Nutzer ihre Aufgaben innerhalb akzeptabler Zeit- und Fehlergrenzen erledigen können. Denial of Service (DoS) bedeutet den Verlust oder die erhebliche Einschränkung dieser Verfügbarkeit. Distributed Denial of Service (DDoS) bezeichnet koordinierte Überlastung aus vielen Quellen. Dafür müssen weder Dateien gestohlen noch Administratorzugänge kompromittiert worden sein.

### Warum es funktioniert
Jede Komponente hat begrenzte Kapazität: Internetanbindung, Paketverarbeitung, Verbindungstabellen, Worker, Datenbanken und Abhängigkeiten. Ein Engpass kann Warteschlangen, Zeitüberschreitungen und Wiederholungsversuche auslösen. Sichtbar werden langsame Websites, Spielabbrüche, gestörte Telefonie oder ein unerreichbares Netz. Verteilte Angriffe können kompromittierte Geräte oder reflektierten Verkehr nutzen; die sichtbare Quelle beweist nicht, wer dahintersteht.

### Angriff oder Störung?
Ein Besucheransturm, Softwarefehler, Routingproblem, DNS-Ausfall oder Backup kann ähnliche Symptome hervorrufen. Erst untersuchen, dann bewerten. DDoS kann zudem als Ablenkung dienen; Anmeldungen und Integrität weiterhin überwachen.

### Inhalt dieses Handbuchs
- Architektur und Auswirkungen der häufigsten Angriffskategorien.
- Engpässe erkennen und mögliche Ursachen unterscheiden.
- Schutz für Heimnetze, Webanwendungen, Dedicated- und Gameserver.
- Provider-Koordination, Beweissicherung, Wiederherstellung und genehmigte Übungen.

Keine Angriffsprogramme, Zielsuche, Listen exponierter Reflektoren oder Umgehungsanleitungen. Alle Beispieldaten sind fiktiv; das Analysewerkzeug liest ausschließlich lokale CSV-Dateien.

### Quellen und Vertiefung

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

<a name="chapter-02"></a>

## 02. Netzwerkgrundlagen

### Der Weg zum Dienst
Eine IP-Adresse bezeichnet einen erreichbaren Netzendpunkt; DNS verknüpft Namen mit Einträgen; Routing bestimmt den Paketweg. IPv4 und IPv6 können unterschiedliche Routing- und Schutzregeln haben. Ein Port bezeichnet einen Transportdienst, keinen physischen Netzwerkanschluss.

| Ebene | Aufgabe | Betriebsindikatoren |
|---|---|---|
| L3 | IP und Routing | Auslastung, Paketverlust |
| L4 | TCP und UDP | Paketrate, Verbindungszustand, Wiederholungen |
| L7 | HTTP, Anwendungsprotokolle | Anfragerate, Latenz, Fehler |

TCP baut gewöhnlich eine Verbindung auf und bestätigt Daten. UDP überträgt einzelne Datagramme ohne TCP-Verbindungsverwaltung. Anwendungen können zusätzliche Zuverlässigkeit auf UDP aufbauen. TLS schützt Kommunikationsinhalte, erhöht aber nicht automatisch die Kapazität.

### Geschützter Pfad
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

### Quellen und Vertiefung

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

<a name="chapter-03"></a>

## 03. IP-Exposition und Privatsphäre

Öffentliche Dienste brauchen erreichbare Adressen. Eine öffentliche IP ist kein Passwort und verrät für sich genommen weder die genaue Identität noch den exakten Aufenthaltsort einer Person. Direkter Zugang kann jedoch dazu führen, dass Verkehr am vorgesehenen Proxy vorbei das eigene Netz erreicht. Heimanschlüsse können wechselnde Adressen haben; Carrier-NAT erschwert die Zuordnung.

### Eigene Exposition erfassen
- DNS-Einträge eigener Zonen, Hosting-Panel, IPv4-/IPv6-Zuweisungen und Eingangsregeln überprüfen.
- Dokumentieren, welche Dienste absichtlich öffentlich, nur per Proxy oder ausschließlich im Verwaltungsnetz erreichbar sein sollen.
- P2P-Einstellungen, Screenshots, Logs und öffentliche Repositories auf unnötig veröffentlichte eigene Informationen prüfen.
- Prüfen, ob eine geschützte Anwendung zusätzlich direkt öffentlich erreichbar ist. Einschränkungen nur am eigenen Deployment oder mit Provider-Werkzeugen validieren.

Web-Origins möglichst hinter authentifizierten oder beschränkten Verbindungen betreiben. Bei einer veröffentlichten Origin-IP eine eventuelle Adressänderung mit dem Provider abstimmen und Monitoring sowie Freigaben anpassen. IP-Wechsel ohne Behebung der Ursache ist kein dauerhafter Schutz.

### Grenzen
Ein VPN kann für bestimmte Verbindungen die sichtbare Adresse ändern, schützt aber nicht automatisch einen bereits überlasteten Heimanschluss. Keine Anonymitätsgarantie. Niemals allein anhand einer IP eine Person identifizieren oder beschuldigen.

### Quellen und Vertiefung

- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)
- [Cloudflare — DDoS Protection for Spectrum](https://developers.cloudflare.com/spectrum/about/ddos-for-spectrum/)

---

<a name="chapter-04"></a>

## 04. Angriffskategorien und Mechanismen

DDoS-Kategorien beschreiben die erschöpfte Ressource, nicht jedes einzelne Paket. Ein Vorfall kann mehrere Kategorien kombinieren.

| Kategorie | Mechanismus | Beobachtung |
|---|---|---|
| Volumetrisch | Verkehr sättigt einen Pfad | Leitung nahe Kapazität, Verlust |
| Protokoll | Paket- oder Verbindungsverarbeitung erschöpft | Drops, unvollständige Sitzungen, volle Queues |
| Anwendung | Anfragen verbrauchen Anwendungsressourcen | Hohe Latenz, volle Worker, 5xx-Fehler |
| Multi-Vector | Mehrere Engpässe gleichzeitig | Netz- und Dienstmetriken verschlechtern sich |

### Häufige Beispiele
- **UDP-/ICMP-Flood:** ungewöhnlich starker Datagramm- oder Kontrollverkehr belastet Bandbreite und Verarbeitung. Legitimem UDP und ICMP kommt weiterhin Bedeutung zu, auch für Diagnostik und IPv6.
- **TCP-SYN-Flood:** der Verbindungsaufbau kann Zustand belegen; weniger Sitzungen werden abgeschlossen als erwartet. SYN-Schutz und vorgelagerte Filter helfen.
- **HTTP-Flood:** Anwendungsanfragen überlasten Worker, Caches oder Datenbanken, auch ohne Leitungssättigung.
- **Slow HTTP:** lange unvollständige oder ungewöhnlich langsame Anfragen belegen Ressourcen. Zeitlimits mit Rücksicht auf langsame legitime Clients konfigurieren.
- **Reflexion/Verstärkung:** Antworten zwischengeschalteter Dienste sammeln sich an einem anderen Endpunkt. Quellvalidierung und Upstream-Kapazität sind relevant.

Vom beobachteten Schaden ausgehen: Wo entstehen Verlust, Warteschlangen oder Zustandsaufbau? Nicht allein nach Zielport einordnen. Möglichst gezielte, getestete Maßnahmen wählen.

### Quellen und Vertiefung

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

<a name="chapter-05"></a>

## 05. Botnetze, Spoofing und Reflexion

Ein Botnetz besteht aus Geräten, die ohne Zustimmung der Eigentümer kontrolliert werden. Infizierte Computer, Router, Server oder schlecht gepflegte IoT-Geräte können beteiligt sein. Betreiber können Verkehr über viele Netze koordinieren. Nicht jeder verteilte Vorfall stammt von kompromittierten Geräten, und nicht jede auffällige IP gehört zu einem Angreifer.

### Reflexion und Quellvalidierung
IP-Quelladressen können unzuverlässig sein, wenn Netze ausgehenden Verkehr nicht ausreichend validieren. Bei Reflexion senden zwischengeschaltete Dienste Antworten an den scheinbaren Ursprung; Verstärkung beschreibt Fälle mit größerem Antwort- als Ausgangsverkehr. Sichtbarer Verkehr kann daher von unbeteiligten Dritten stammen. Dienstbetreiber sollten unnötige Exposition vermeiden, rekursive und administrative Dienste beschränken, Software aktualisieren und ungewöhnlichen ausgehenden Verkehr beobachten. Netzbetreiber können Quelladressvalidierung nach BCP 38 und ergänzenden Empfehlungen einsetzen.

### Eigene Geräte schützen
1. Werkspasswörter ersetzen und MFA für Verwaltungszugänge aktivieren.
2. Sicherheitsupdates installieren, nicht mehr unterstützte Systeme ablösen und unnötige Fernverwaltung abschalten.
3. IoT- und Verwaltungsgeräte segmentieren; Zugriff auf benötigte Funktionen beschränken.
4. Ungewöhnlichen ausgehenden Verkehr und Anmeldeänderungen untersuchen. Verdächtige Geräte isolieren und mit vertrauenswürdiger Firmware oder Images wiederherstellen.

Keine Vergeltung gegen beobachtete Quellen. Mit Provider oder zuständigem Abuse-Kontakt zusammenarbeiten und Beweise geschützt aufbewahren.

### Quellen und Vertiefung

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [RFC Editor — RFC 2827 (BCP 38)](https://www.rfc-editor.org/info/rfc2827/)

---

<a name="chapter-06"></a>

## 06. Monitoring und Baselines

### Normalbetrieb erfassen
Repräsentative Werktage, Wochenenden und Spitzenzeiten getrennt messen. Abtastintervall, Leitungskapazität, Servergröße und Änderungen notieren. Für die zeitliche Zuordnung UTC verwenden. Einen Fünf-Minuten-Mittelwert nicht kommentarlos mit einer Sekundenspitze vergleichen.

| Metrik | Einheit | Interpretation |
|---|---|---|
| Ein-/ausgehender Durchsatz | bit/s | Nähe zur Leitungskapazität kann Überlastung bedeuten |
| Paketrate | Pakete/s | Verarbeitungsdruck auch bei moderatem Durchsatz |
| Drops und Verlust | Anzahl oder % | Gerät oder Pfad mit Verlusten lokalisieren |
| Aktive Sitzungen | Anzahl | Verbindungszustand und Worker |
| Anfragen | Anfragen/s | Anwendungsnachfrage |
| p95-Latenz | ms | 95 % der Werte liegen höchstens hier |
| HTTP 5xx | % | Serverfehler, nicht zwingend DDoS |
| CPU/RAM, Warteschlangen | %, Anzahl | Lokaler oder abhängiger Engpass |

Bei einem kumulativen Byte-Zähler: Differenz × 8 geteilt durch vergangene Sekunden ergibt bit/s. Bei Zähler-Reset das Intervall als ungültig markieren. Für Verlust- und Fehlerraten den Nenner definieren.

### Alarme
Standortspezifische Schwellen anhand von Historie und Kapazität bestimmen. Möglichst zwei unabhängige Signale korrelieren. Edge-Alarm von Auswirkung am Origin unterscheiden. Externe Erreichbarkeitschecks über genehmigte Monitoring-Standorte ergänzen. Fehlalarme nach legitimen Ereignissen prüfen und Schwellen mit dokumentiertem Rollback anpassen.

Siehe [Offline-CSV-Labor](#chapter-13) für ein reproduzierbares Beispiel.

### Quellen und Vertiefung

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Linux kernel — Interface statistics](https://docs.kernel.org/networking/statistics.html)

---

<a name="chapter-07"></a>

## 07. Verfügbarkeitsstörungen diagnostizieren

### Triage-Matrix
| Beobachtung | Mögliche Ursache | Nächster Check |
|---|---|---|
| Alle Dienste unerreichbar | ISP-Störung, Leitungssättigung, Routing | Providerstatus und Edge-Graph |
| Nur Spielabbruch | Spielprozess, Protokollüberlastung, Wartung | Spielzustand und Providerdaten |
| Website meldet 502/503 | Origin-/DB-Ausfall, Überlastung | Proxy- und Origin-Logs |
| DNS schlägt fehl | Resolver oder autoritativer DNS | DNS-Providerstatus |
| Hohe CPU, Leitung normal | Teure Anfragen, Bug, Hintergrundjob | Prozesse und Warteschlangen |
| Nur ein Nutzer betroffen | Client-ISP, Gerät, lokales WLAN | Unabhängige Meldungen vergleichen |

### Ablauf
```mermaid
flowchart TD
 A[Verfügbarkeitsalarm] --> B{Mehrere Nutzer betroffen?}
 B -->|Nein| C[Clientpfad untersuchen]
 B -->|Ja| D{Upstream überlastet?}
 D -->|Ja| E[Provider eskalieren]
 D -->|Nein oder unklar| F[DNS, Anwendung, Host prüfen]
 E --> G[Belege korrelieren]
 F --> G
 G --> H[Maßnahme freigeben, Wirkung prüfen]
```

Bekanntes, Vermutetes und Unbekanntes getrennt notieren. Uhren synchronisieren. Providerdaten anfordern, bevor niedriger lokaler Durchsatz als Ausschluss eines Angriffs gewertet wird. IPs sind technische Beobachtungen, keine Täterbeweise. Bei Hinweisen auf eine Kompromittierung eine zusätzliche Incident-Untersuchung beginnen.

### Quellen und Vertiefung

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)

---

<a name="chapter-08"></a>

## 08. Mitigation und resiliente Architektur

### Schutz nach Position
| Maßnahme | Position | Nutzen | Grenze |
|---|---|---|---|
| Upstream-Scrubbing | Providernetz | Filtert vor eigener Leitung | Abdeckung produktabhängig |
| CDN/Anycast-Edge | Verteiltes Netz | Liefert cachebare Inhalte nahe Nutzer aus | Nicht cachebarer oder direkter Verkehr erreicht ggf. Origin |
| WAF und Rate-Limits | Anwendungsebene | Reduziert auffällige Anfragen | Fehlalarme, kein universeller L3/L4-Schutz |
| Firewall | Host-/Netzgrenze | Beschränkt exponierte Dienste | Stellt keine volle Upstream-Leitung wieder her |
| Circuit Breaker, Queue-Limits | Anwendung | Begrenzt abhängige Überlastung | Kann gültige Anfragen abweisen |
| Redundanz DNS/Deployment | Infrastruktur | Reduziert einzelne Ausfallpunkte | Unabhängige Abhängigkeiten und Tests nötig |

### Umsetzung
Mit Inventar, Geschäftsauswirkung, Baseline und Providerkapazität beginnen. Änderungsberechtigung und Rollback definieren. Verwaltungszugriff minimieren, Abhängigkeiten isolieren und Backups pflegen. Rate-Limits wenn möglich zunächst beobachtend einsetzen, Auswirkungen prüfen und schrittweise aktivieren. Zugriff für Monitoring und Verwaltung erhalten.

Traffic-Shedding und Blackholing durch Provider sind letzte Optionen: Das Verwerfen von Verkehr kann Kollateralschäden begrenzen, aber einen Dienst unerreichbar machen. Routingänderungen nie unüberlegt anwenden. Mit Betreiber abstimmen und Folgen dokumentieren.

Schutz nach Architektur-, Provider-, DNS- oder Adressänderungen überprüfen und genehmigte Failover-Übungen durchführen.

### Quellen und Vertiefung

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

<a name="chapter-09"></a>

## 09. Dedicated Server, VPS und FiveM

### Den richtigen Schutz wählen
CPU, RAM und SSD bestimmen DDoS-Resilienz nicht allein. Eine dedizierte 1-Gbit/s-Leitung ersetzt keine vorgelagerte Mitigation. Beim Hoster nach Schutz für Spiel-TCP/UDP, IPv4 und IPv6, dauerhaftem oder ausgelöstem Filterbetrieb, verfügbaren Metriken und Notfallsupport fragen. Fehlalarme, Nullroutes, Nutzungsgrenzen und SLA klären.

### FiveM und Echtzeitspiele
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

### Quellen und Vertiefung

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — DDoS Protection for Spectrum](https://developers.cloudflare.com/spectrum/about/ddos-for-spectrum/)

---

<a name="chapter-10"></a>

## 10. Webschutz und Cloudflare

### Architektur
Ein Reverse Proxy empfängt Anfragen und leitet ausgewählten Verkehr an den Origin. Ein CDN kann geeignete Inhalte aus dem Cache ausliefern; eine WAF bewertet Anfragen. Geschützt wird nur Verkehr, der diese Kontrollen tatsächlich durchläuft. Cloudflares gewöhnlicher HTTP-Reverse-Proxy und TCP-/UDP-Proxy-Produkte haben unterschiedliche Protokoll- und Tarifgrenzen. Vor Einsatz aktuelle Dokumentation prüfen.

### Bereitstellung
- [ ] Gewünschte DNS-Einträge erfassen und geschützte Webeinträge gegebenenfalls über den Proxy führen.
- [ ] Origin-TLS und Authentifizierung mit unterstützten Methoden konfigurieren.
- [ ] Origin-Zugriff auf erwartete vertrauenswürdige Proxy- oder Privatpfade beschränken; IPv4 und IPv6 prüfen.
- [ ] Geeignete öffentliche Inhalte cachen, private Seiten und Zugangsdaten nicht unbeabsichtigt cachen.
- [ ] Verwaltete Regeln prüfen und Rate-Limits anhand legitimen Verkehrs und Nutzerauswirkungen abstimmen.
- [ ] Login, Checkout, APIs und Monitoring von autorisierten Clients aus prüfen.
- [ ] Notfall-Rollback und Supportkontakte dokumentieren.

Edge-Sicherheitsdashboard zeigt mitigierten Verkehr; Origin-Logs zeigen verbleibende Belastung. Client-IP-Header nur von vertrauenswürdigen Proxys akzeptieren. Breite Länder-/ASN-Sperren nicht pauschal nutzen: legitime Nutzer können Netze, VPNs oder Mobilfunkgateways teilen. Spielprotokolle und Hoster-Schutz separat bestätigen.

### Quellen und Vertiefung

- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)
- [Cloudflare — DDoS Protection for Spectrum](https://developers.cloudflare.com/spectrum/about/ddos-for-spectrum/)
- [Cloudflare — Spectrum protocols per plan](https://developers.cloudflare.com/spectrum/protocols-per-plan/)

---

<a name="chapter-11"></a>

## 11. Linux, Windows Server und Heimnetze

### Linux-Beobachtung (nur lesend)
Auf dem eigenen autorisierten Host ausführen. Die Befehle erzeugen keinen Testverkehr und ändern keine Konfiguration.

```bash
ip -s link
ss -s
uptime
free -h
```

Interface-Drops, Verbindungsübersicht, Last und RAM mit Baseline vergleichen. Zähler können nach Neustarts zurückgesetzt sein. Anwendungs- und Firewall-Logs angemessen aufbewahren; bei Überlastung kann lückenloses Logging Speicher füllen.

### Windows Server (nur lesend)
In einer autorisierten PowerShell-Sitzung:

```powershell
Get-NetAdapterStatistics
Get-NetTCPConnection | Group-Object State | Select-Object Name,Count
Get-CimInstance Win32_OperatingSystem | Select-Object FreePhysicalMemory
```

Der Speicherwert wird in KiB angegeben. Die Leistungsüberwachung kann CPU-, Netzwerk- und Anwendungszähler über Zeit erfassen. Firewall-Profile pflegen und Notfallzugang vor Änderungen sicherstellen. Keine generischen Blockregeln blind in Produktion übernehmen.

### Heimnetz
Wenn der ganze Anschluss unbrauchbar wird, Zeitpunkt, WAN-Status des Routers und betroffene Geräte notieren; ISP kontaktieren. Beobachtungen sichern, bevor der Router wiederholt neu gestartet wird. Eigene Portfreigaben, UPnP und Fernverwaltung prüfen; Unnötiges deaktivieren. Firmware aktualisieren, individuelle Passwörter nutzen und IoT möglichst trennen. IP-Wechsel kann in Einzelfällen helfen, ist aber keine Garantie. Die lokale Firewall kann vorgelagerte Überlastung nicht beheben. Bei begleitenden Drohungen Nachrichten sichern und an Plattform bzw. zuständige Stellen melden.

### Quellen und Vertiefung

- [Linux kernel — Interface statistics](https://docs.kernel.org/networking/statistics.html)
- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)

---

<a name="chapter-12"></a>

## 12. Incident Response und Beweissicherung

### Während eines Vorfalls
1. Privates Incident-Ticket eröffnen, Koordinator benennen, erste Beobachtungszeit in UTC notieren.
2. Auswirkungen über Nutzer, Standorte und Dienste bestätigen. Providerstatus, Leitungsgraphen, Anwendungsfehler und letzte Änderungen sichern.
3. Notfallkanal des ISP/Hosters kontaktieren; eigene betroffene Assets und Symptome beschreiben, keine unbelegten Anschuldigungen.
4. Genehmigte Maßnahmen mit Provider und Verantwortlichen wählen. Jede Änderung, Zeit, Ergebnis und Rollback-Verantwortlichen notieren.
5. Nutzer über unabhängigen Statuskanal informieren. Keine internen IPs, Rohlogs oder vermeintlichen Täteridentitäten veröffentlichen.
6. Wiederherstellung mit externen Checks, Metriken und Nutzermeldungen bestätigen; temporäre Kontrollen bei Sicherheit schrittweise zurücknehmen.
7. Ursachenorientierte Nachbesprechung durchführen und Verbesserungen verfolgen.

### Integrität der Beweise
Originalexporte geschützt aufbewahren: UTC-Zeitzone, Erfassungszeit, Quelle, Bearbeiter und Incident-ID. Nur relevante Informationen nach geltenden Vorgaben sammeln. Hashes der Originaldateien getrennt speichern; Zugriff und Weitergabe chronologisch dokumentieren. Geteilte Kopien um personenbezogene Daten, Tokens, Cookies und interne Adressen bereinigen. Ein Hash bestätigt Dateiintegrität, nicht die Wahrheit einer Schlussfolgerung.

### Beispiel Schweregrade
SEV-1: kritischer Ausfall für viele Nutzer oder geschäfts-/sicherheitskritischer Schaden; Incident-Leitung aktivieren. SEV-2: erhebliche Einschränkung bei teilweise laufendem Dienst; Koordinator und Eskalation. SEV-3: begrenzter Umfang oder verdächtige Anomalie ohne erhebliche Auswirkung; beobachten und untersuchen. Definitionen der Organisation anpassen. Siehe [Vorlagen](#chapter-14).

### Quellen und Vertiefung

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)

---

<a name="chapter-13"></a>

## 13. Offline-Labor zur Telemetrieanalyse

Die Übung erzeugt **keinen Netzwerkverkehr**. Sie analysiert die synthetische Reihe in [examples/telemetry.csv](../examples/telemetry.csv). Das Beispiel stellt einen fiktiven Dienst mit 1-Gbit/s-Anbindung dar. Die Zahlen sind erfunden, keine Angriffsprofile oder Messdaten.

### Ausführen
Im Repository-Hauptverzeichnis mit Python ab Version 3.10:

```bash
python tools/analyze_telemetry.py examples/telemetry.csv --capacity-mbps 1000
python -m unittest discover -s tests -v
```

Das Werkzeug prüft Zeitstempel, Einheiten, nichtnegative Werte und Prozentgrenzen. Es berechnet Leitungsauslastung und markiert mehrere unabhängige Symptome. Die Kennzeichnungen Netz- oder Anwendungsdruck beweisen keinen Angriff.

### Untersuchen
1. Frühe Zeilen mit der Baseline vergleichen: Welche Signale ändern sich zuerst?
2. Intervalle mit nahezu voller Leitung und höherem Verlust finden. Warum wäre die Host-Firewall hier zu spät?
3. Anwendungsdruck bei relativ normaler Leitung finden. Welche Origin-Metriken fehlen?
4. Wiederherstellung finden. Welche Belege braucht man vor Incident-Abschluss?

### Erwartete Interpretation
Die fiktive Reihe enthält Normalbetrieb, Netzdruck, Anwendungsdruck und Erholung. Vergleichbare Symptome können bei einem legitimen Ereignis oder Ausfall auftreten. Das Werkzeug dient der manuellen Triage, niemals automatisierten Sperrentscheidungen. Beispielschwellen vor Einsatz echter Daten durch genehmigte standortspezifische Werte ersetzen; Ausgaben vor Weitergabe anonymisieren.

---

<a name="chapter-14"></a>

## 14. Incident-Vorlagen und Checklisten

### Incident-Protokoll
In ein privates Ticketsystem kopieren.
| Feld | Wert |
|---|---|
| Incident-ID / Schwere | [ID / SEV] |
| Erste Beobachtung (UTC) | [Zeit] |
| Eigener betroffener Dienst | [Dienst / Asset-ID] |
| Kundenauswirkung | [Symptome / Umfang] |
| Beweise | [private Links / Hashes] |
| Vermutete Ursache / Sicherheit | [Hypothese / unbekannt] |
| Koordinator / Providerticket | [Kontakt / ID] |
| Änderungen / Rollback | [Zeit / Entscheidung / Zuständiger] |
| Wiederherstellung | [Checks / Zeit] |
| Folgeaktion | [Aufgabe / Verantwortlicher / Frist] |

### Nachricht an den Provider
**Betreff:** Vermutete Verfügbarkeitsstörung – Bitte um Upstream-Untersuchung

Guten Tag, wir betreiben [Dienst / Kunden-ID]. Seit [UTC-Zeit] melden berechtigte Nutzer [Symptome]. Unsere Beobachtungen: [Durchsatz, Verlust, Fehler, Umfang]. Bitte prüfen Sie, ob Ihr Netz Überlastung oder Mitigationsereignisse beobachtet, beraten Sie uns zu verfügbaren Schutzmaßnahmen und teilen Sie uns die Ticketreferenz mit. Bereinigte Belege stellen wir über Ihren sicheren Supportkanal bereit. Vielen Dank.

### Öffentliche Statusmeldung
Wir untersuchen eine Verfügbarkeitsstörung von [öffentlicher Dienst]. Wir arbeiten mit unserem Infrastrukturprovider zusammen. Die Ursache ist noch nicht bestätigt. Nächstes Update: [Zeit / Zeitzone].

### Abschluss
- [ ] Unabhängige Verfügbarkeitschecks erfolgreich.
- [ ] Durchsatz, Verlust, Latenz und Fehler im erwarteten Bereich.
- [ ] Nutzer bestätigen Funktion; erneute Störungen überwachen.
- [ ] Temporäre Änderungen geprüft und zurückgenommen oder akzeptiert.
- [ ] Beweise privat gesichert und Verbesserungen zugewiesen.
- [ ] Gegebenenfalls sachliche Zusammenfassung ohne unbelegte Täterzuordnung veröffentlichen.

---

<a name="chapter-15"></a>

## 15. Ethik, Autorisierung und Rechtsrahmen

Nicht genehmigte Störung fremder Dienste kann reale Schäden verursachen und gegen Strafrecht, Verträge und Nutzungsbedingungen verstoßen. In Deutschland kann vorsätzliche erhebliche Störung je nach konkretem Sachverhalt unter § 303b StGB (Computersabotage) fallen. Andere Rechtsordnungen einschließlich Timor-Leste haben eigene Gesetze. Dieses Projekt beansprucht keine Auslegung des timoresischen Strafrechts; konkrete Fragen mit qualifizierter Rechtsberatung vor Ort klären.

### Autorisierung
- [ ] Schriftliche Zustimmung des Asset-Eigentümers und ggf. betroffenen Providers.
- [ ] Festgelegter Umfang, genehmigte Ziele, Methode und maximale Auswirkungen.
- [ ] Abgestimmtes Wartungsfenster, Verantwortliche und sofortiger Abbruchmechanismus.
- [ ] Schutz Dritter, gemeinsam genutzter Infrastruktur und produktiver Nutzer.
- [ ] Ergebnis und Bereinigung dokumentieren. Keine Tests außerhalb des vereinbarten Umfangs.

Für öffentliche Forschung Offline-Daten, fiktive Fallbeispiele und isolierte Simulationen nutzen. Keine Zugangsdaten, personenbezogenen Informationen oder fremden Verkehr sammeln. Vertragsbedingungen und Offenlegungsrichtlinien beachten. Bei Drohungen Beweise sichern und über Plattform, Provider sowie zuständige Stellen melden; keine Vergeltung.

Der Bildungs- und Verteidigungszweck ist keine Autorisierung. Es wird keine Verbindung zu Behörden, Regierungen oder Herstellern behauptet. Allgemeine Information, keine Rechtsberatung.

### Quellen und Vertiefung

- [Germany — § 303b StGB (Computersabotage)](https://www.gesetze-im-internet.de/stgb/__303b.html)
- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)

---

<a name="chapter-16"></a>

## 16. Fiktive Fallbeispiele

Diese Übungsfälle sind erfunden, keine Beschreibungen realer Opfer.

### A – Gameserver verliert Verbindung
Spieler mehrerer Netze werden getrennt. Host-CPU normal, Provider-Edge zeigt überlasteten Pfad und Verlust. Der Koordinator eröffnet ein Ticket, bestätigt den Schutz für das Spielprotokoll und teilt Zeitdaten sowie Graphen privat. Nach Providermaßnahmen erholt sich der Dienst. Lehre: Normale CPU schließt Upstream-Überlastung nicht aus.

### B – Webanwendung wird langsam
Anfragen langsam, Fehler steigen, Leitung normal. DB-Pool erschöpft. Ein kürzliches Release hat eine Query verändert. Verantwortliche rollen das Release zurück und prüfen Cache sowie Abhängigkeitsgrenzen. Lehre: Ein serverseitiges Problem kann L7-DDoS ähneln; Alternativhypothese prüfen.

### C – Heimanschluss hat Latenz
Ein Haushalt meldet während des Spielens hohe Latenz. Die WAN-Leitung ist durch ein geplantes Cloud-Backup eines Familiengeräts ausgelastet. Genehmigtes Pausieren stellt den Dienst wieder her. Lehre: Client-, Router- und Provider-Beobachtungen vor Bewertung vergleichen.

### D – Mehrere Symptome
Ein Betrieb bemerkt ein Upstream-Mitigationsevent und erhöhte Loginfehler. Incident-Leitung koordiniert Netzrecovery und beauftragt separat eine Anmeldeanalyse. Logs werden gesichert; Nutzer erhalten sachliche Updates ohne Verdächtigungen. Lehre: Verfügbarkeit und Kontosicherheit parallel prüfen.

Für jeden Fall eine Hypothese, zwei stützende Beobachtungen, eine Alternativursache, den Verantwortlichen und ein Erholungskriterium notieren. Keine Täteridentitäten erfinden.

---

<a name="chapter-17"></a>

## 17. FAQ und Glossar

### Fragen
**Bedeutet eine öffentliche IP, dass ich gehackt wurde?** Nein. Sie kann erreichbar sein und braucht Expositionsschutz, beweist aber keine Kompromittierung.

**Kann ich alle bösartigen IPs sperren?** Quelllisten sind unvollständig und können geteilte oder gefälschte Adressen enthalten. Provider-Mitigation und beleggestützte gezielte Kontrollen einsetzen.

**Verhindert ein schneller Server DDoS?** Er kann lokale Reserven erhöhen, nicht die Kapazität vorgelagerter Engpässe.

**Schützt ein VPN oder CDN jeden Dienst?** Nein, es kommt auf Pfad, Protokoll, Konfiguration und Kapazität an.

**Ist hoher Verkehr immer bösartig?** Nein. Werbung, Updates, Backups oder Bugs verursachen ebenfalls Spitzen.

**Sollte ich die beobachtete Quelle selbst stören?** Nein. Melden und über autorisierte Kanäle koordinieren.

### Glossar
| Begriff | Definition |
|---|---|
| ASN | Nummer eines autonomen Routingsystems |
| Anycast | Gleiche Dienstadresse von mehreren Netzstandorten angekündigt |
| Baseline | Erwartetes Verhalten im repräsentativen Normalbetrieb |
| bps / pps / rps | Bits, Pakete bzw. Anfragen pro Sekunde |
| CDN | Verteiltes Inhaltsauslieferungsnetz |
| DDoS | Verteilter Denial of Service |
| Edge / Origin | Vorgelagerte Infrastruktur / Backend |
| ICMP | IP-Kontroll- und Diagnoseprotokoll |
| MFA | Mehrfaktor-Authentifizierung |
| p95 | 95. Perzentil |
| Scrubbing | Filtern unerwünschten Verkehrs im leistungsfähigen Netz |
| SLO | Zielwert für Dienstqualität |
| Upstream | Dem lokalen Anschluss vorgelagertes Netz |
| WAF | Web Application Firewall |
| UTC | Koordinierte Weltzeit |

---

<a name="chapter-18"></a>

## 18. Vorbereitung und kontinuierliche Verbesserung

### Vor einer Störung
- [ ] Kritische Dienste, Verantwortliche, Abhängigkeiten und tolerierbare Ausfallzeit erfassen.
- [ ] Abgedeckte Protokolle, Adressfamilien und IPs beim Provider bestätigen.
- [ ] Geschäftliche SLOs und gemessene technische Schwellen definieren.
- [ ] Private Notfallkontakte, Ticketzugriff, Statusseite und Out-of-Band-Verwaltung einrichten.
- [ ] Backup/Restore, Monitoring-Aufbewahrung, MFA, Updates und minimale Rechte sicherstellen.
- [ ] Rollback und Recovery in genehmigten Umgebungen testen; schriftlich dokumentieren.

### Tabletop-Übung
Ein Moderator stellt einen fiktiven Incident-Verlauf bereit. Das Team übt Auswirkungsbewertung, Provider-Anfragen, Freigabe einer Maßnahme, Nutzerupdates und Erholungskriterien. Kein Netzwerkverkehr wird erzeugt. Bei jeder Entscheidung fragen: Was ist bekannt, was unklar, wer ist zuständig und welche Nebenwirkungen sind vertretbar?

### Verbesserungszyklus
Provider-Abdeckung und Dienstinventar regelmäßig überprüfen, Kontakte nach Personalwechsel aktualisieren. Nach Vorfällen Erkennungs-, Eskalations- und Wiederherstellungsdauer, Verfügbarkeit und Fehlalarmschäden messen. Metriken für Verbesserungen, nicht für Schuldzuweisung nutzen. Aufgaben mit Verantwortlichen und Frist erfassen und Abschluss belegen.

Beispiel: „Hosting-Verantwortlicher bestätigt IPv6-Spielschutz und dokumentiert Eskalation im privaten Runbook.“ Messbares Abschlusskriterium sind datierte Providerantwort und geprüfter Inventareintrag.

Das Handbuch ist eine Grundlage, keine Zertifizierung oder Verfügbarkeitsgarantie. Architektur anhand tatsächlicher Verträge, Bedrohungen und Rahmenbedingungen bewerten.

### Quellen und Vertiefung

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — DDoS Protection for Spectrum](https://developers.cloudflare.com/spectrum/about/ddos-for-spectrum/)

---

<a name="chapter-19"></a>

## 19. Vertiefung: Überlastung auf Netzwerkebene

### Engpass verfolgen
Provider-Edge, Anschlussleitung, virtueller Switch, NIC oder Weiterleitungspfad können unabhängig Kapazitätsgrenzen erreichen. Paketverarbeitung kann selbst bei moderater Bitrate begrenzen. Interface-Zähler zeigen womöglich nur Verkehr nach Filtern statt des gesamten Eingangs. Provider- und Kundenmessungen im gleichen UTC-Fenster und Intervall vergleichen.

| Signal | Mögliche Interpretation |
|---|---|
| Provider-Eingang hoch, Origin niedrig | Upstream-Filter, Drops oder Pfadüberlastung |
| Hoher Verlust über mehrere Protokolle | Gemeinsamer Netzengpass |
| Host empfängt Verkehr, Anwendung stabil | Filterung möglicherweise wirksam; weiter beobachten |
| Nur ein Netz erreicht Dienst nicht | Peering-, Routing- oder Clientproblem |

### Legitime Kommunikation schützen
ICMP unterstützt Diagnostik und wesentliche Netzwerkfunktionen; pauschale Sperren können Fehler verursachen, besonders bei IPv6. Filter nach Protokollfunktion und geprüftem Bedarf gestalten. Monitoringzugriff erhalten und Mitigationsbericht des Providers anfordern, statt einem einzelnen Host-Zähler zu vertrauen.

Teilt Infrastruktur eine Leitung mit anderen Kunden, Routingänderungen vorher mit Provider abstimmen. Dokumentieren, ob eine Maßnahme die Erreichbarkeit erhält oder vorübergehend opfert.

### Quellen und Vertiefung

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Linux kernel — Interface statistics](https://docs.kernel.org/networking/statistics.html)

---

<a name="chapter-20"></a>

## 20. Vertiefung: Transport und Verbindungszustand

TCP-Verbindungsverwaltung beansprucht Ressourcen bei Clients, Servern und Zwischenkomponenten. Bei Überlastung können unvollständige Sitzungen, Retransmits und Backlog-Indikatoren zunehmen. UDP hat keinen TCP-Handshake, Anwendungen und Sicherheitsgeräte können aber eigene Zustände pflegen.

| Beobachtung | Vor Entscheidung prüfen |
|---|---|
| Viele unvollständige TCP-Sitzungen | Edge-Zähler, Abschlussrate, legitime Erreichbarkeit |
| Etablierte Verbindungen steigen | Nutzerwachstum, Keep-Alive, Worker-Belegung |
| UDP-Drops steigen | Provider-Filterung, Leitung, Spiel-/Sprachdienst |
| Verbindungstabelle fast voll | Zustand Firewall/Load Balancer, normale Spitzen |

### Defensives Design
Unterstützten Verbindungsschutz und passend dimensionierte Queues einsetzen, keine undokumentierten Tuningwerte. Idle- und Request-Timeouts an Anforderungen anpassen. Unabhängige Workloads getrennt begrenzen, damit kein Dienst die komplette Zustandstabelle belegt. Firewall-Ressourcen überwachen und soweit möglich unabhängige Verwaltung vorhalten. Providerfilterung ist relevant, wenn Paketverarbeitung oder Leitung begrenzen.

Bei Zustandsvergleichen NAT, Load Balancer, Protokollunterschiede und Stichproben beachten. Ein Statuszähler allein beweist keine Angriffsabsicht.

### Quellen und Vertiefung

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

<a name="chapter-21"></a>

## 21. Vertiefung: Anwendungen und DNS-Verfügbarkeit

Anwendungsdruck zeigt sich oft durch höhere Antwortlatenz, volle Worker-Pools, DB-Zeitüberschreitungen oder Fehlerwellen. Die Anwendung kann auch ohne große Verkehrsspitze Ressourcen verlieren. Beim DNS rekursive Auflösung, autoritativen DNS und nachgelagerte Clients getrennt betrachten; ein Auflösungsproblem lässt eine gesunde Website offline erscheinen.

### Schutz nach Komponente
| Komponente | Kontrolle | Verifikation |
|---|---|---|
| Edge | Verwaltete WAF, gezielte Limits | Legitime Nutzung funktioniert |
| Cache | Geeignete öffentliche Cache-Regeln | Keine privaten Daten zwischen Nutzern |
| Worker | Begrenzte Queues, faire Budgets | Antwort- und Abweisungsverhalten |
| Datenbank | Poolgrenzen, Indizes, Query-Monitoring | Weniger Wartezeit ohne fachliche Fehler |
| DNS | Resilienter autoritativer Dienst, Monitoring | Mehrere Standorte lösen korrekt auf |

Maximale Anfragegröße, Timeouts und Validierung an Anforderungen anpassen; wenn authentifizierte Identität verfügbar ist, sinnvoll pro Konto begrenzen. Auch legitime Client-Retries können eine Anwendung überlasten; unterstütztes exponentielles Backoff mit Jitter einsetzen. Rollouts überwachen und bei Regressionen zurückrollen.

Nicht allein anhand User-Agent oder Herkunftsland missbräuchliche Nutzer bestimmen. Anfrageergebnisse, legitime Muster und Folgen von Fehlalarmen überprüfen. Keine rohen URL-Parameter, Session-Tokens oder persönlichen Kennungen aus Logs veröffentlichen.

### Quellen und Vertiefung

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---
