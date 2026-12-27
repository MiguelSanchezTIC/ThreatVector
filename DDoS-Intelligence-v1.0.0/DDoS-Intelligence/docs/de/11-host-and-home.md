# Linux, Windows Server und Heimnetze

[Inhalt](README.md) · [Zurück](10-web-cloudflare.md) · [Weiter](12-incident-response.md)

[English](../en/11-host-and-home.md) · [Deutsch](../de/11-host-and-home.md) · [Tetun](../tet/11-host-and-home.md)

## Linux-Beobachtung (nur lesend)
Auf dem eigenen autorisierten Host ausführen. Die Befehle erzeugen keinen Testverkehr und ändern keine Konfiguration.

```bash
ip -s link
ss -s
uptime
free -h
```

Interface-Drops, Verbindungsübersicht, Last und RAM mit Baseline vergleichen. Zähler können nach Neustarts zurückgesetzt sein. Anwendungs- und Firewall-Logs angemessen aufbewahren; bei Überlastung kann lückenloses Logging Speicher füllen.

## Windows Server (nur lesend)
In einer autorisierten PowerShell-Sitzung:

```powershell
Get-NetAdapterStatistics
Get-NetTCPConnection | Group-Object State | Select-Object Name,Count
Get-CimInstance Win32_OperatingSystem | Select-Object FreePhysicalMemory
```

Der Speicherwert wird in KiB angegeben. Die Leistungsüberwachung kann CPU-, Netzwerk- und Anwendungszähler über Zeit erfassen. Firewall-Profile pflegen und Notfallzugang vor Änderungen sicherstellen. Keine generischen Blockregeln blind in Produktion übernehmen.

## Heimnetz
Wenn der ganze Anschluss unbrauchbar wird, Zeitpunkt, WAN-Status des Routers und betroffene Geräte notieren; ISP kontaktieren. Beobachtungen sichern, bevor der Router wiederholt neu gestartet wird. Eigene Portfreigaben, UPnP und Fernverwaltung prüfen; Unnötiges deaktivieren. Firmware aktualisieren, individuelle Passwörter nutzen und IoT möglichst trennen. IP-Wechsel kann in Einzelfällen helfen, ist aber keine Garantie. Die lokale Firewall kann vorgelagerte Überlastung nicht beheben. Bei begleitenden Drohungen Nachrichten sichern und an Plattform bzw. zuständige Stellen melden.

## Quellen und Vertiefung

- [Linux kernel — Interface statistics](https://docs.kernel.org/networking/statistics.html)
- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)

---

[Inhalt](README.md) · [Zurück](10-web-cloudflare.md) · [Weiter](12-incident-response.md)
