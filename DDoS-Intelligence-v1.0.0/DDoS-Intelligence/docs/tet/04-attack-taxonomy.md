# Kategoria no mekanizmu atake

[Índise](README.md) · [Kotuk](03-ip-exposure.md) · [Oin](05-botnets-reflection.md)

[English](../en/04-attack-taxonomy.md) · [Deutsch](../de/04-attack-taxonomy.md) · [Tetun](../tet/04-attack-taxonomy.md)

Kategoria DDoS deskreve rekursu ne’ebé lakon kapasidade, la’ós pakote ida-idak. Insidente bele kombina kategoria oioin.

| Kategoria | Mekanizmu | Observasaun |
|---|---|---|
| Volumétriku | Tráfiku barak halo ligasaun nakonu | Ligasaun besik kapasidade, perda pakote |
| Protokolu | Prosesamentu koneksaun ka pakote la natoon | Drop, sesaun inkompletu, fila boot |
| Aplikasaun | Pedidu konsome rekursu aplikasaun | Laténsia aas, worker nakonu, erru 5xx |
| Multi-vector | Problema kapasidade hamutuk | Métrika rede no servisu sai aat |

## Ezemplu komún
- **UDP/ICMP flood:** tráfiku datagrama ka mensajen kontrolu barak liu bele halo largura-banda no prosesamentu nakonu. UDP no ICMP lejítimu importante ba diagnóstiku no IPv6.
- **TCP SYN flood:** prosesu hahú koneksaun bele konsome estadu; sesaun kompletu menus. Protesaun SYN no filtrajen upstream bele ajuda.
- **HTTP flood:** pedidu aplikasaun halo worker, cache ka baze dadus nakonu, maski ligasaun seidauk nakonu.
- **Slow HTTP:** pedidu inkompletu ka neineik durante tempu naruk okupa rekursu. Konfigura timeout apropriadu ba kliente lejítimu.
- **Reflesaun/amplifikasaun:** resposta husi servisu intermediáriu akumula iha enderesu seluk. Validasaun fonte no kapasidade upstream importante.

Hahú husi impaktu observadu: iha ne’ebé pakote lakon, fila ka estadu aumenta? Keta klasifika deit tuir porta destinu. Hili mitigasaun espesífika ne’ebé testadu.

## Fonte no leitura tan

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

[Índise](README.md) · [Kotuk](03-ip-exposure.md) · [Oin](05-botnets-reflection.md)
