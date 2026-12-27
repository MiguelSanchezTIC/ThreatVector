# Servidor dedikadu, VPS no FiveM

[Índise](README.md) · [Kotuk](08-mitigation.md) · [Oin](10-web-cloudflare.md)

[English](../en/09-hosting-and-fivem.md) · [Deutsch](../de/09-hosting-and-fivem.md) · [Tetun](../tet/09-hosting-and-fivem.md)

## Hili protesaun apropriada
CPU, RAM no SSD mesak la determina reziliénsia DDoS. Ligasaun dedikada 1 Gbit/s la hanesan mitigasaun upstream. Husu hosting se proteje tráfiku jogu TCP/UDP, IPv4 no IPv6, filtrajen sempre ativa ka ativa bainhira iha alerta, métrika ne’ebé disponivel no apoiu emerjénsia. Klarifika alerta falsu, null route, limite utilizasaun no SLA.

## FiveM no jogu tempu reál
Separa endpoint jogu públiku, portál web, administrasaun (txAdmin ka ekivalente), SSH/RDP no baze dadus. Admin no baze dadus privadu ka restritu. Uza MFA se suporta. Prepara asesu administrasaun out-of-band autorizadu. Atualiza software jogu no rekursu; teste mudansa antes produsaun.

Monitoriza jogadór deskonektadu, desempenhu tick/rekursu, CPU host, taxa pakote no largura-banda provedór. Lag bele rezulta husi script ka baze dadus, la’ós necessariamente DDoS. Proxy HTTP ba painel web la proteje automaticamente protokolu jogu hotu.

| Superfísie | Objetivu protesaun |
|---|---|
| Jogu públiku | Filtrajen upstream kompatível protokolu |
| Portál web | HTTPS, CDN/WAF, restrisaun orijen |
| Painel admin | Asesu privadu, MFA, log auditoria |
| Baze dadus | Rede privadu, priviléjiu mínimu, backup |
| Administrasaun | Asesu independente no rekuperasaun testada |

Dokumenta endpoint no dependénsia iha inventáriu privadu, la’ós repositóriu públiku. Koordena teste kapasidade autorizadu ho hosting liuhosi dokumentu hakerek.

## Fonte no leitura tan

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — DDoS Protection for Spectrum](https://developers.cloudflare.com/spectrum/about/ddos-for-spectrum/)

---

[Índise](README.md) · [Kotuk](08-mitigation.md) · [Oin](10-web-cloudflare.md)
