# Análize: transporte no presaun sesaun

[Índise](README.md) · [Kotuk](19-network-layer.md) · [Oin](21-application-layer.md)

[English](../en/20-transport-layer.md) · [Deutsch](../de/20-transport-layer.md) · [Tetun](../tet/20-transport-layer.md)

Jestaun koneksaun TCP presiza rekursu iha kliente, servidor no ekipamentu intermediáriu. Durante sobrekarga, sesaun inkompletu, retransmisaun no sinal backlog bele aumenta. UDP la iha handshake TCP maibé aplikasaun no ekipamentu seguransa bele rai estadu rasik.

| Observasaun | Verifika antes desizaun |
|---|---|
| Sesaun TCP inkompletu barak | Kontadór edge, taxa kompleta, disponibilidade lejítima |
| Koneksaun estabelecida aumenta | Kresimentu utilizadór, keep-alive, worker |
| Drop UDP aumenta | Filtrajen provedór, ligasaun, saúde jogu/voz |
| Tabela koneksaun besik limite | Estadu firewall/load balancer no demanda piku normál |

## Dezeñu defensivu
Uza protesaun koneksaun suportada no fila ho dimensaun apropriada, la uza valor tuning la dokumentadu. Reviza timeout idle no pedidu tuir nesesidade aplikasaun. Limita workload independente separadamente atu servisu ida la konsome tabela tomak. Monitoriza rekursu firewall no prepara administrasaun independente se bele. Filtrajen transporte provedór importante se to’o limite prosesamentu pakote ka ligasaun.

Bainhira kompara estadu, konsidera NAT, load balancer, diferensa protokolu no amostragem. Kontajen estadu mesak la prova intensaun atake.

## Fonte no leitura tan

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

[Índise](README.md) · [Kotuk](19-network-layer.md) · [Oin](21-application-layer.md)
