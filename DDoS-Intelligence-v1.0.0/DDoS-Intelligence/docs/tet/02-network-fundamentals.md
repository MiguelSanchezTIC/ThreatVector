# Fundamentu rede

[Índise](README.md) · [Kotuk](01-introduction.md) · [Oin](03-ip-exposure.md)

[English](../en/02-network-fundamentals.md) · [Deutsch](../de/02-network-fundamentals.md) · [Tetun](../tet/02-network-fundamentals.md)

## Dalan ba servisu
Enderesu IP identifika pontu rede ne’ebé asesível; DNS liga naran ho rejistu; routing determina dalan pakote. IPv4 no IPv6 bele iha politika routing no protesaun diferente. Porta identifika servisu iha nivel transporte, la’ós porta fízika.

| Kamada | Funsaun | Sinal operasionál |
|---|---|---|
| L3 | IP no routing | Utilizasaun ligasaun, perda pakote |
| L4 | TCP no UDP | Taxa pakote, estadu koneksaun, retransmisaun |
| L7 | HTTP, protokolu aplikasaun | Taxa pedidu, laténsia, erru |

TCP normalmente harii koneksaun no konfirma dadus. UDP haruka datagrama independente. Aplikasaun bele aumenta fiabilidade iha UDP. TLS proteje konteúdu komunikasaun, maibé kapasidade sei limitadu.

## Dalan ho protesaun
```mermaid
flowchart LR
 U[Utilizadór] --> E[Protesaun upstream / edge]
 E --> F[Firewall orijen]
 F --> A[Aplikasaun]
 A --> D[Baze dadus / dependénsia]
 M[Monitorizasaun] -. observa .-> E
 M -. observa .-> A
```

Identifika kapasidade no responsavel ba kada ligasaun. Firewall iha kotuk ligasaun ne’ebé nakonu la bele restaura asesu, maski rejeita pakote la desejadu hotu. Provedór no servidor orijen observa tráfiku diferente.

## Fonte no leitura tan

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

[Índise](README.md) · [Kotuk](01-introduction.md) · [Oin](03-ip-exposure.md)
