# Análize: kongestaun kamada rede

[Índise](README.md) · [Kotuk](18-preparedness.md) · [Oin](20-transport-layer.md)

[English](../en/19-network-layer.md) · [Deutsch](../de/19-network-layer.md) · [Tetun](../tet/19-network-layer.md)

## Akompaña pontu kapasidade
Edge provedór, ligasaun asesu, switch virtuál, NIC ka dalan encaminhamentu bele to’o limite kapasidade independentemente. Prosesamentu pakote bele sai limite maski taxa bit moderadu. Kontadór interface bele hatudu deit tráfiku depois filtru, la’ós entrada hotu. Kompara medisaun provedór no kliente iha janela UTC no intervalu hanesan.

| Sinal | Interpretasaun posível |
|---|---|
| Entrada provedór boot, orijen ki’ik | Filtrajen upstream, drop ka kongestaun |
| Perda aas iha protokolu barak | Problema kapasidade partilladu |
| Host simu tráfiku, aplikasaun estável | Filtrajen bele efetivu; kontinua observa |
| Rede ida deit la to’o servisu | Problema peering, routing ka kliente |

## Proteje komunikasaun lejítima
ICMP suporta diagnóstiku no funsaun rede esensiál; blokeiu jerál bele kria falla, liuliu IPv6. Dezenha filtru tuir funsaun protokolu no nesesidade verifikada. Preserva asesu monitorizasaun no husu rezumu mitigasaun provedór, la depende deit ba kontadór host ida.

Se infraestrutura fahe ligasaun ho kliente seluk, koordena ho provedór antes muda routing. Dokumenta se medida preserva ka sakrifika disponibilidade endpoint.

## Fonte no leitura tan

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Linux kernel — Interface statistics](https://docs.kernel.org/networking/statistics.html)

---

[Índise](README.md) · [Kotuk](18-preparedness.md) · [Oin](20-transport-layer.md)
