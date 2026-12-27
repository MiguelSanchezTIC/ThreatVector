# Diagnóstiku insidente disponibilidade

[Índise](README.md) · [Kotuk](06-monitoring.md) · [Oin](08-mitigation.md)

[English](../en/07-diagnosis.md) · [Deutsch](../de/07-diagnosis.md) · [Tetun](../tet/07-diagnosis.md)

## Matriz triagem
| Observasaun | Kauza posível | Verifikasaun |
|---|---|---|
| Servisu hotu la asesível | Falla ISP, ligasaun nakonu, routing | Estadu provedór no gráfiku edge |
| Jogu deit deskonekta | Prosesu jogu, kongestaun, manutensaun | Saúde jogu no dadus provedór |
| Website 502/503 | Falla orijen/baze dadus, sobrekarga | Log proxy no orijen |
| DNS falla | Problema resolver ka DNS autoritativu | Estadu provedór DNS |
| CPU aas, rede normál | Pedidu todan, bug, tarefa | Prosesu no fila aplikasaun |
| Utilizadór ida deit | ISP kliente, ekipamentu, Wi-Fi | Kompara relatóriu independente |

## Fluxu
```mermaid
flowchart TD
 A[Alerta disponibilidade] --> B{Utilizadór barak afetadu?}
 B -->|Lae| C[Investiga dalan kliente]
 B -->|Sin| D{Upstream nakonu?}
 D -->|Sin| E[Eskala ba provedór]
 D -->|Lae ka la klaru| F[Verifika DNS, aplikasaun no host]
 E --> G[Korelasiona evidénsia]
 F --> G
 G --> H[Aplika mitigasaun autorizada no verifica]
```

Rejista faktu, suspeita no informasaun ne’ebé seidauk hatene separadamente. Sinkroniza oras. Husu dadus ba provedór antes konklui tráfiku lokál ki’ik katak la iha atake. IP mak observasaun téknika, la prova identidade. Se iha sinal kompromisu, hahú investigasaun ketak.

## Fonte no leitura tan

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)

---

[Índise](README.md) · [Kotuk](06-monitoring.md) · [Oin](08-mitigation.md)
