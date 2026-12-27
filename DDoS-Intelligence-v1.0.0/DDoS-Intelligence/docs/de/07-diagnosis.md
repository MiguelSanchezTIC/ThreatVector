# Verfügbarkeitsstörungen diagnostizieren

[Inhalt](README.md) · [Zurück](06-monitoring.md) · [Weiter](08-mitigation.md)

[English](../en/07-diagnosis.md) · [Deutsch](../de/07-diagnosis.md) · [Tetun](../tet/07-diagnosis.md)

## Triage-Matrix
| Beobachtung | Mögliche Ursache | Nächster Check |
|---|---|---|
| Alle Dienste unerreichbar | ISP-Störung, Leitungssättigung, Routing | Providerstatus und Edge-Graph |
| Nur Spielabbruch | Spielprozess, Protokollüberlastung, Wartung | Spielzustand und Providerdaten |
| Website meldet 502/503 | Origin-/DB-Ausfall, Überlastung | Proxy- und Origin-Logs |
| DNS schlägt fehl | Resolver oder autoritativer DNS | DNS-Providerstatus |
| Hohe CPU, Leitung normal | Teure Anfragen, Bug, Hintergrundjob | Prozesse und Warteschlangen |
| Nur ein Nutzer betroffen | Client-ISP, Gerät, lokales WLAN | Unabhängige Meldungen vergleichen |

## Ablauf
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

## Quellen und Vertiefung

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)

---

[Inhalt](README.md) · [Zurück](06-monitoring.md) · [Weiter](08-mitigation.md)
