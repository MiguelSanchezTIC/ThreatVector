# Botnet, spoofing no reflesaun

[Índise](README.md) · [Kotuk](04-attack-taxonomy.md) · [Oin](06-monitoring.md)

[English](../en/05-botnets-reflection.md) · [Deutsch](../de/05-botnets-reflection.md) · [Tetun](../tet/05-botnets-reflection.md)

Botnet mak grupu ekipamentu ne’ebé kontroladu la ho konsentimentu na’in. Komputadór, router, servidor ka IoT infetadu bele partisipa. Operadór bele koordena tráfiku husi rede barak. La’ós insidente distribuídu hotu mai husi ekipamentu infetadu, no IP ho tráfiku barak la sai prova atake.

## Reflesaun no validasaun fonte
Enderesu IP fonte bele la fiável se rede la valida tráfiku sai. Iha reflesaun, servisu intermediáriu haruka resposta ba orijen aparente; amplifikasaun akontese bainhira tráfiku resposta boot liu tráfiku inisiál. Tan ne’e tráfiku bele mai husi ema terseiru inosente. Operadór servisu tenke evita expozisaun desnesesária, restrinje servisu rekursivu no administrativu, atualiza software no monitoriza tráfiku sai anormál. Operadór rede bele aplika validasaun enderesu fonte tuir BCP 38.

## Proteje ekipamentu rasik
1. Troka password fábrica no ativa MFA ba konta administrasaun.
2. Instala atualizasaun seguransa, troka sistema la hetan apoiu ona no desativa administrasaun remota la nesesária.
3. Separa IoT no rede administrasaun; restrinje asesu tuir nesesidade.
4. Reviza tráfiku sai no mudansa login estranju. Izola ekipamentu suspeitu no restaura ho firmware ka imajen fiável.

Keta ataka fonte ne’ebé observa. Koordena ho provedór ka kontaktu abuse apropriadu no rai evidénsia ho seguransa.

## Fonte no leitura tan

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [RFC Editor — RFC 2827 (BCP 38)](https://www.rfc-editor.org/info/rfc2827/)

---

[Índise](README.md) · [Kotuk](04-attack-taxonomy.md) · [Oin](06-monitoring.md)
