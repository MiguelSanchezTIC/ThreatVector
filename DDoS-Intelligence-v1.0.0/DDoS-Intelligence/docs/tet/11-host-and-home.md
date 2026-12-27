# Linux, Windows Server no rede uma

[Índise](README.md) · [Kotuk](10-web-cloudflare.md) · [Oin](12-incident-response.md)

[English](../en/11-host-and-home.md) · [Deutsch](../de/11-host-and-home.md) · [Tetun](../tet/11-host-and-home.md)

## Observasaun Linux (lee deit)
Halo iha host rasik autorizadu. Komandu sira la kria tráfiku teste no la muda konfigurasaun.

```bash
ip -s link
ss -s
uptime
free -h
```

Kompara drop interface, rezumu koneksaun, carga no memória ho baseline. Kontadór bele reset depois reboot. Rai log aplikasaun no firewall ho retensaun apropriada; log eventu hotu durante sobrekarga bele halo armazenamentu nakonu.

## Windows Server (lee deit)
Iha sesaun PowerShell autorizada:

```powershell
Get-NetAdapterStatistics
Get-NetTCPConnection | Group-Object State | Select-Object Name,Count
Get-CimInstance Win32_OperatingSystem | Select-Object FreePhysicalMemory
```

Valor memória iha KiB. Performance Monitor bele rejista kontadór CPU, rede no aplikasaun durante tempu. Mantein perfil firewall no garante asesu emerjénsia antes mudansa. Keta kopia regra blokeiu jenériku ba produsaun sem avaliasaun.

## Rede uma
Se ligasaun uma tomak la funsiona, rejista oras, estadu WAN router no ekipamentu afetadu; kontaktu ISP. Rai observasaun antes reboot repetidu. Reviza port forwarding rasik, UPnP no administrasaun remota; desativa buat la nesesáriu. Atualiza firmware, uza password úniku no separa IoT se suporta. Muda IP bele ajuda iha kazu balu maibé la iha garantia. Firewall lokál la bele hadi’a kongestaun upstream. Se iha ameasa, preserva mensajen no relata ba plataforma ka autoridade apropriada.

## Fonte no leitura tan

- [Linux kernel — Interface statistics](https://docs.kernel.org/networking/statistics.html)
- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)

---

[Índise](README.md) · [Kotuk](10-web-cloudflare.md) · [Oin](12-incident-response.md)
