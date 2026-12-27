# Resposta insidente no evidénsia

[Índise](README.md) · [Kotuk](11-host-and-home.md) · [Oin](13-offline-lab.md)

[English](../en/12-incident-response.md) · [Deutsch](../de/12-incident-response.md) · [Tetun](../tet/12-incident-response.md)

## Durante insidente
1. Loke ticket privadu, nomeia koordenadór no rejista oras observasaun dahuluk iha UTC.
2. Konfirma impaktu ba utilizadór, fatin no servisu. Halibur estadu provedór, gráfiku ligasaun, erru aplikasaun no mudansa foin lalais.
3. Kontaktu kanal emerjénsia ISP/hosting. Deskreve asset rasik afetadu no sintoma, la halo akuzasaun sem evidénsia.
4. Hili mitigasaun autorizada ho provedór no responsavel. Rejista mudansa, oras, rezultadu no responsavel rollback.
5. Informa utilizadór liuhosi kanal status independente. Keta publika IP internu, log brutu ka identidade suspeitu.
6. Konfirma rekuperasaun ho verifikasaun externa, métrika no relatóriu utilizadór. Hasai kontrolu temporáriu gradualmente se seguru.
7. Halo revizaun sem kulpa no akompaña asaun korektiva.

## Integridade evidénsia
Rai exportasaun orijinál ho seguransa, timezone UTC, oras kolekta, fonte, operadór no ID insidente. Halibur informasaun relevante deit tuir politika aplikável. Kalkula hash ficheiru orijinál no rai separadu; dokumenta asesu no transferénsia kronolojika. Hasai dadus pesoál, token, cookie no enderesu internu husi kópia públika. Hash konfirma integridade ficheiru, la prova konkluzaun.

## Ezemplu severidade
SEV-1: servisu krítiku la disponivel ba ema barak ka impaktu krítiku; ativa lideransa insidente. SEV-2: degradásaun boot ho servisu parsiál; nomeia koordenadór no eskala. SEV-3: impaktu limitadu ka anomalia suspeita sem impaktu signifikativu; monitoriza no investiga. Adapta definisaun ba organizasaun. Haree [modelu](14-templates.md).

## Fonte no leitura tan

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)

---

[Índise](README.md) · [Kotuk](11-host-and-home.md) · [Oin](13-offline-lab.md)
