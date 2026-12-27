# Mitigasaun no arkitetura reziliente

[Índise](README.md) · [Kotuk](07-diagnosis.md) · [Oin](09-hosting-and-fivem.md)

[English](../en/08-mitigation.md) · [Deutsch](../de/08-mitigation.md) · [Tetun](../tet/08-mitigation.md)

## Protesaun tuir pozisaun
| Kontrolu | Fatin | Benefísiu | Limitasaun |
|---|---|---|---|
| Scrubbing upstream | Rede provedór | Filtra antes ligasaun rasik | Kobertura depende produtu |
| CDN/Anycast edge | Rede distribuída | Serve cache besik utilizadór | Tráfiku diretu bele to’o orijen |
| WAF no rate limit | Edge aplikasaun | Reduz pedidu abuzivu | Alerta falsu; la proteksaun L3/L4 universál |
| Firewall | Limite host/rede | Restrinje servisu expostu | La restaura upstream nakonu |
| Circuit breaker, limite fila | Aplikasaun | Kontén sobrekarga dependénsia | Bele rejeita pedidu válidu |
| Redundánsia DNS/deployment | Infraestrutura | Reduz pontu falla únika | Presiza dependénsia independente no teste |

## Prinsípiu implementasaun
Hahú ho inventáriu servisu, impaktu negósiu, baseline no kapasidade provedór. Define sé bele muda filtru no oinsá fila konfigurasaun. Limita asesu administrasaun, izola dependénsia no mantein backup. Se bele, uza rate limit iha modu observasaun uluk, reviza impaktu no ativa gradualmente. Preserva asesu monitorizasaun no administrasaun.

Traffic shedding no blackholing husi provedór mak opsaun ikus: rejeisaun tráfiku bele prevene impaktu ba servisu seluk, maibé servisu afetadu bele la asesível. Keta muda routing la ho planeamentu; koordena ho operadór no dokumenta impaktu.

Reviza protesaun depois mudansa arkitetura, provedór, DNS ka enderesu. Halo ezersísiu failover ho autorizasaun.

## Fonte no leitura tan

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

[Índise](README.md) · [Kotuk](07-diagnosis.md) · [Oin](09-hosting-and-fivem.md)
