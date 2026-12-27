# Monitorizasaun no baseline

[Índise](README.md) · [Kotuk](05-botnets-reflection.md) · [Oin](07-diagnosis.md)

[English](../en/06-monitoring.md) · [Deutsch](../de/06-monitoring.md) · [Tetun](../tet/06-monitoring.md)

## Estabelese komportamentu normál
Sukat loron servisu, fin-de-semana no oras ho tráfiku boot separadamente. Rejista intervalu sukat, kapasidade ligasaun, tamañu servidor no mudansa deployment. Uza UTC atu korelasiona tempu. La kompara média minutu lima ho piku segundu ida sem esplika diferensa.

| Métrika | Unidade | Interpretasaun |
|---|---|---|
| Throughput tama/sai | bit/s | Besik kapasidade bele hatudu kongestaun |
| Taxa pakote | pakote/s | Presaun prosesamentu bele aas |
| Drop no perda | kontajen ka % | Identifika ekipamentu ka dalan ho perda |
| Sesaun ativa | kontajen | Estadu koneksaun no worker |
| Pedidu | pedidu/s | Demanda aplikasaun |
| Laténsia p95 | ms | 95% valor la liu valor ida-ne’e |
| HTTP 5xx | % | Erru servidor, la obrigatoriamente DDoS |
| CPU/RAM, fila | %, kontajen | Problema rekursu lokál ka dependénsia |

Ba kontadór byte kumulativu, kalkula diferensa × 8 divide ho segundu ne’ebé liu. Se kontadór reset, marka intervalu inválidu. Define denominadór ba taxa perda no erru.

## Alerta
Define limiar tuir dadus istóriku no kapasidade lokal. Korelasiona sinal independente rua se bele. Diferensia alerta edge husi impaktu servidor orijen. Teste disponibilidade husi fatin monitorizasaun autorizadu. Reviza alerta falsu no dokumenta dalan atu fila fali konfigurasaun.

Haree [laboratóriu CSV offline](13-offline-lab.md) ba ezemplu.

## Fonte no leitura tan

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Linux kernel — Interface statistics](https://docs.kernel.org/networking/statistics.html)

---

[Índise](README.md) · [Kotuk](05-botnets-reflection.md) · [Oin](07-diagnosis.md)
