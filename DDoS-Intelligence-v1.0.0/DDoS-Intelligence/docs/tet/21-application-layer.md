# Análize: disponibilidade aplikasaun no DNS

[Índise](README.md) · [Kotuk](20-transport-layer.md)

[English](../en/21-application-layer.md) · [Deutsch](../de/21-application-layer.md) · [Tetun](../tet/21-application-layer.md)

Presaun aplikasaun dala barak hatudu laténsia naruk, pool worker nakonu, timeout baze dadus ka erru barak. Aplikasaun bele lakon rekursu maski la iha piku tráfiku boot. Ba DNS, separa rezolusaun rekursiva, DNS autoritativu no kliente; falla rezolusaun bele halo website saudável parese offline.

## Kontrolu tuir komponente
| Komponente | Kontrolu | Verifikasaun |
|---|---|---|
| Edge | WAF jere, limite espesífiku | Utilizasaun lejítima funsiona |
| Cache | Politika cache públiku apropriada | Dadus privadu la fahe entre utilizadór |
| Worker | Fila limitadu, rekursu justu | Resposta no rejeisaun |
| Baze dadus | Limite pool, índise, monitorizasaun query | Tempu hein menus sem erru |
| DNS | Servisu autoritativu reziliente, monitorizasaun | Fatin oioin rezolve loos |

Ajusta tamañu máximu pedidu, timeout no validasaun tuir nesesidade aplikasaun; uza limite kada konta se identidade autentikada disponivel. Pedidu repetidu husi kliente lejítimu bele halo sobrekarga; uza exponential backoff ho jitter tuir kliente suporta. Monitoriza rollout no halo rollback se iha regresu.

Keta identifika utilizadór abuzivu deit tuir user agent ka nasaun fonte. Reviza rezultadu pedidu, padraun lejítimu no impaktu alerta falsu. Keta publika parámetru URL brutu, token sesaun ka identifikadór pesoál husi log.

## Fonte no leitura tan

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

[Índise](README.md) · [Kotuk](20-transport-layer.md)
