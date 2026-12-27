# Linux, Windows Server and home networks

[Contents](README.md) · [Previous](10-web-cloudflare.md) · [Next](12-incident-response.md)

[English](../en/11-host-and-home.md) · [Deutsch](../de/11-host-and-home.md) · [Tetun](../tet/11-host-and-home.md)

## Linux observations (read-only)
Run on your own authorized host. These commands do not generate test traffic or change configuration.

```bash
ip -s link
ss -s
uptime
free -h
```

Compare interface drops, connection summaries, load and memory to baseline. Counters may reset after reboot. Use application and firewall logging with suitable retention; logging every event during overload can fill storage.

## Windows Server observations (read-only)
In an authorized PowerShell session:

```powershell
Get-NetAdapterStatistics
Get-NetTCPConnection | Group-Object State | Select-Object Name,Count
Get-CimInstance Win32_OperatingSystem | Select-Object FreePhysicalMemory
```

The memory value is in KiB. Performance Monitor can record CPU, network and application counters over time. Maintain firewall profiles and ensure emergency access before changing them. Do not copy generic blocking rules into a production server.

## Home networking
If the entire home connection becomes unusable, capture the time, router WAN status and affected devices; contact the ISP. Do not reboot repeatedly before saving observations. Review your own port forwards, UPnP and remote-management settings; disable what is not needed. Keep firmware updated, passwords unique, and separate IoT from trusted devices where supported. An address change may help only in some cases; it is not guaranteed. A local firewall cannot repair congestion upstream. If threats accompany the outage, preserve messages and report through the platform or appropriate authorities.

## Sources and further reading

- [Linux kernel — Interface statistics](https://docs.kernel.org/networking/statistics.html)
- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)

---

[Contents](README.md) · [Previous](10-web-cloudflare.md) · [Next](12-incident-response.md)
