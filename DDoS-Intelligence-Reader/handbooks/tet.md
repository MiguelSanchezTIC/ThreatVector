# DDoS Intelligence — Tetun

[Repository](../README.md) · [English](en.md) · [Deutsch](de.md) · [Tetun](tet.md)

## Índise

1. [Introdusaun ba Denial of Service](#chapter-01)
2. [Fundamentu rede](#chapter-02)
3. [Expozisaun IP no privasidade](#chapter-03)
4. [Kategoria no mekanizmu atake](#chapter-04)
5. [Botnet, spoofing no reflesaun](#chapter-05)
6. [Monitorizasaun no baseline](#chapter-06)
7. [Diagnóstiku insidente disponibilidade](#chapter-07)
8. [Mitigasaun no arkitetura reziliente](#chapter-08)
9. [Servidor dedikadu, VPS no FiveM](#chapter-09)
10. [Protesaun web no Cloudflare](#chapter-10)
11. [Linux, Windows Server no rede uma](#chapter-11)
12. [Resposta insidente no evidénsia](#chapter-12)
13. [Laboratóriu offline analiza telemetria](#chapter-13)
14. [Modelu insidente no lista verifikasaun](#chapter-14)
15. [Étika, autorizasaun no kontestu legál](#chapter-15)
16. [Estudu kazu fiktísiu](#chapter-16)
17. [FAQ no glosáriu](#chapter-17)
18. [Preparasaun no melloramentu kontinuu](#chapter-18)
19. [Análize: kongestaun kamada rede](#chapter-19)
20. [Análize: transporte no presaun sesaun](#chapter-20)
21. [Análize: disponibilidade aplikasaun no DNS](#chapter-21)

<a name="chapter-01"></a>

## 01. Introdusaun ba Denial of Service

Servisu disponivel bainhira utilizadór lejítimu bele halo nia servisu ho tempu no erru ne’ebé aseitável. Denial of Service (DoS) mak situasaun ne’ebé servisu lakon ka menus disponivel. Distributed Denial of Service (DDoS) mak sobrekarga koordinada husi fonte barak. Ne’e la presiza na’ok ficheiru, asesu administradór ka ezekusaun kódigu remotamente.

### Tanbasá ne’e bele akontese
Komponente hotu iha kapasidade limitadu: ligasaun internet, prosesamentu pakote, tabela koneksaun, worker, baze dadus no dependénsia. Engpan bele kria fila, timeout no pedidu repetidu. Sintoma bele inklui website neineik, jogadór deskonektadu, komunikasaun ne’ebé falla ka rede la asesível. Fonte pakote la prova sé mak halo atake.

### Atake ka falla normal?
Vizitante barak, bug software, problema routing, falla DNS ka backup bele hatudu sintoma hanesan. Investiga uluk antes determina intensaun. DDoS bele distrai ekipa; kontinua monitoriza login no integridade dadus.

### Matéria iha matadalan ida-ne’e
- Arkitetura no efeitu kategoria atake komún.
- Identifika problema kapasidade no diferensia kauza posível.
- Protesaun rede uma, aplikasaun web, servidor dedikadu no servidor jogu.
- Koordenasaun ho provedór, preservasaun evidénsia, rekuperasaun no ezersísiu autorizadu.

Matadalan la inklui programa atake, instrusaun buka alvu, lista refletór expostu ka bypass protesaun. Ezemplu sira fiktísiu; ferramenta analiza deit ficheiru CSV lokál.

### Fonte no leitura tan

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

<a name="chapter-02"></a>

## 02. Fundamentu rede

### Dalan ba servisu
Enderesu IP identifika pontu rede ne’ebé asesível; DNS liga naran ho rejistu; routing determina dalan pakote. IPv4 no IPv6 bele iha politika routing no protesaun diferente. Porta identifika servisu iha nivel transporte, la’ós porta fízika.

| Kamada | Funsaun | Sinal operasionál |
|---|---|---|
| L3 | IP no routing | Utilizasaun ligasaun, perda pakote |
| L4 | TCP no UDP | Taxa pakote, estadu koneksaun, retransmisaun |
| L7 | HTTP, protokolu aplikasaun | Taxa pedidu, laténsia, erru |

TCP normalmente harii koneksaun no konfirma dadus. UDP haruka datagrama independente. Aplikasaun bele aumenta fiabilidade iha UDP. TLS proteje konteúdu komunikasaun, maibé kapasidade sei limitadu.

### Dalan ho protesaun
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

### Fonte no leitura tan

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

<a name="chapter-03"></a>

## 03. Expozisaun IP no privasidade

Servisu públiku presiza enderesu ne’ebé asesível. IP públiku la’ós password no la hatudu automaticamente identidade ka fatin ezatu ema nian. Maibé asesu diretu bele lori tráfiku ba rede la liuhosi proxy ne’ebé planeadu. IP rezidensiál bele muda; Carrier NAT halo atribuisaun difísil.

### Inventáriu expozisaun rasik
- Reviza rejistu DNS zona rasik, painel hosting, atribuisaun IPv4/IPv6 no politika tama.
- Dokumenta servisu públiku, servisu proxy deit no servisu administrasaun privadu.
- Reviza konfigurasaun P2P, screenshot, log no repositóriu públiku ba informasaun rasik ne’ebé la presiza publika.
- Konfirma se aplikasaun protejida iha asesu diretu públiku. Valida restrisaun iha deployment rasik ka ho ferramenta provedór autorizadu.

Proteje servidor orijen web ho koneksaun autentikada ka restrita. Se IP orijen sai públiku, koordena mudansa enderesu ho provedór no atualiza monitorizasaun no lista permisaun. Muda IP mesak la resolvu kauza.

### Limitasaun
VPN bele muda IP visível ba koneksaun balu, maibé la proteje ligasaun lokál ne’ebé nakonu ona. La iha garantia anonimatu. Keta akuza ema ida bazeia deit ba IP.

### Fonte no leitura tan

- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)
- [Cloudflare — DDoS Protection for Spectrum](https://developers.cloudflare.com/spectrum/about/ddos-for-spectrum/)

---

<a name="chapter-04"></a>

## 04. Kategoria no mekanizmu atake

Kategoria DDoS deskreve rekursu ne’ebé lakon kapasidade, la’ós pakote ida-idak. Insidente bele kombina kategoria oioin.

| Kategoria | Mekanizmu | Observasaun |
|---|---|---|
| Volumétriku | Tráfiku barak halo ligasaun nakonu | Ligasaun besik kapasidade, perda pakote |
| Protokolu | Prosesamentu koneksaun ka pakote la natoon | Drop, sesaun inkompletu, fila boot |
| Aplikasaun | Pedidu konsome rekursu aplikasaun | Laténsia aas, worker nakonu, erru 5xx |
| Multi-vector | Problema kapasidade hamutuk | Métrika rede no servisu sai aat |

### Ezemplu komún
- **UDP/ICMP flood:** tráfiku datagrama ka mensajen kontrolu barak liu bele halo largura-banda no prosesamentu nakonu. UDP no ICMP lejítimu importante ba diagnóstiku no IPv6.
- **TCP SYN flood:** prosesu hahú koneksaun bele konsome estadu; sesaun kompletu menus. Protesaun SYN no filtrajen upstream bele ajuda.
- **HTTP flood:** pedidu aplikasaun halo worker, cache ka baze dadus nakonu, maski ligasaun seidauk nakonu.
- **Slow HTTP:** pedidu inkompletu ka neineik durante tempu naruk okupa rekursu. Konfigura timeout apropriadu ba kliente lejítimu.
- **Reflesaun/amplifikasaun:** resposta husi servisu intermediáriu akumula iha enderesu seluk. Validasaun fonte no kapasidade upstream importante.

Hahú husi impaktu observadu: iha ne’ebé pakote lakon, fila ka estadu aumenta? Keta klasifika deit tuir porta destinu. Hili mitigasaun espesífika ne’ebé testadu.

### Fonte no leitura tan

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

<a name="chapter-05"></a>

## 05. Botnet, spoofing no reflesaun

Botnet mak grupu ekipamentu ne’ebé kontroladu la ho konsentimentu na’in. Komputadór, router, servidor ka IoT infetadu bele partisipa. Operadór bele koordena tráfiku husi rede barak. La’ós insidente distribuídu hotu mai husi ekipamentu infetadu, no IP ho tráfiku barak la sai prova atake.

### Reflesaun no validasaun fonte
Enderesu IP fonte bele la fiável se rede la valida tráfiku sai. Iha reflesaun, servisu intermediáriu haruka resposta ba orijen aparente; amplifikasaun akontese bainhira tráfiku resposta boot liu tráfiku inisiál. Tan ne’e tráfiku bele mai husi ema terseiru inosente. Operadór servisu tenke evita expozisaun desnesesária, restrinje servisu rekursivu no administrativu, atualiza software no monitoriza tráfiku sai anormál. Operadór rede bele aplika validasaun enderesu fonte tuir BCP 38.

### Proteje ekipamentu rasik
1. Troka password fábrica no ativa MFA ba konta administrasaun.
2. Instala atualizasaun seguransa, troka sistema la hetan apoiu ona no desativa administrasaun remota la nesesária.
3. Separa IoT no rede administrasaun; restrinje asesu tuir nesesidade.
4. Reviza tráfiku sai no mudansa login estranju. Izola ekipamentu suspeitu no restaura ho firmware ka imajen fiável.

Keta ataka fonte ne’ebé observa. Koordena ho provedór ka kontaktu abuse apropriadu no rai evidénsia ho seguransa.

### Fonte no leitura tan

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [RFC Editor — RFC 2827 (BCP 38)](https://www.rfc-editor.org/info/rfc2827/)

---

<a name="chapter-06"></a>

## 06. Monitorizasaun no baseline

### Estabelese komportamentu normál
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

### Alerta
Define limiar tuir dadus istóriku no kapasidade lokal. Korelasiona sinal independente rua se bele. Diferensia alerta edge husi impaktu servidor orijen. Teste disponibilidade husi fatin monitorizasaun autorizadu. Reviza alerta falsu no dokumenta dalan atu fila fali konfigurasaun.

Haree [laboratóriu CSV offline](#chapter-13) ba ezemplu.

### Fonte no leitura tan

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Linux kernel — Interface statistics](https://docs.kernel.org/networking/statistics.html)

---

<a name="chapter-07"></a>

## 07. Diagnóstiku insidente disponibilidade

### Matriz triagem
| Observasaun | Kauza posível | Verifikasaun |
|---|---|---|
| Servisu hotu la asesível | Falla ISP, ligasaun nakonu, routing | Estadu provedór no gráfiku edge |
| Jogu deit deskonekta | Prosesu jogu, kongestaun, manutensaun | Saúde jogu no dadus provedór |
| Website 502/503 | Falla orijen/baze dadus, sobrekarga | Log proxy no orijen |
| DNS falla | Problema resolver ka DNS autoritativu | Estadu provedór DNS |
| CPU aas, rede normál | Pedidu todan, bug, tarefa | Prosesu no fila aplikasaun |
| Utilizadór ida deit | ISP kliente, ekipamentu, Wi-Fi | Kompara relatóriu independente |

### Fluxu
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

### Fonte no leitura tan

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)

---

<a name="chapter-08"></a>

## 08. Mitigasaun no arkitetura reziliente

### Protesaun tuir pozisaun
| Kontrolu | Fatin | Benefísiu | Limitasaun |
|---|---|---|---|
| Scrubbing upstream | Rede provedór | Filtra antes ligasaun rasik | Kobertura depende produtu |
| CDN/Anycast edge | Rede distribuída | Serve cache besik utilizadór | Tráfiku diretu bele to’o orijen |
| WAF no rate limit | Edge aplikasaun | Reduz pedidu abuzivu | Alerta falsu; la proteksaun L3/L4 universál |
| Firewall | Limite host/rede | Restrinje servisu expostu | La restaura upstream nakonu |
| Circuit breaker, limite fila | Aplikasaun | Kontén sobrekarga dependénsia | Bele rejeita pedidu válidu |
| Redundánsia DNS/deployment | Infraestrutura | Reduz pontu falla únika | Presiza dependénsia independente no teste |

### Prinsípiu implementasaun
Hahú ho inventáriu servisu, impaktu negósiu, baseline no kapasidade provedór. Define sé bele muda filtru no oinsá fila konfigurasaun. Limita asesu administrasaun, izola dependénsia no mantein backup. Se bele, uza rate limit iha modu observasaun uluk, reviza impaktu no ativa gradualmente. Preserva asesu monitorizasaun no administrasaun.

Traffic shedding no blackholing husi provedór mak opsaun ikus: rejeisaun tráfiku bele prevene impaktu ba servisu seluk, maibé servisu afetadu bele la asesível. Keta muda routing la ho planeamentu; koordena ho operadór no dokumenta impaktu.

Reviza protesaun depois mudansa arkitetura, provedór, DNS ka enderesu. Halo ezersísiu failover ho autorizasaun.

### Fonte no leitura tan

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

<a name="chapter-09"></a>

## 09. Servidor dedikadu, VPS no FiveM

### Hili protesaun apropriada
CPU, RAM no SSD mesak la determina reziliénsia DDoS. Ligasaun dedikada 1 Gbit/s la hanesan mitigasaun upstream. Husu hosting se proteje tráfiku jogu TCP/UDP, IPv4 no IPv6, filtrajen sempre ativa ka ativa bainhira iha alerta, métrika ne’ebé disponivel no apoiu emerjénsia. Klarifika alerta falsu, null route, limite utilizasaun no SLA.

### FiveM no jogu tempu reál
Separa endpoint jogu públiku, portál web, administrasaun (txAdmin ka ekivalente), SSH/RDP no baze dadus. Admin no baze dadus privadu ka restritu. Uza MFA se suporta. Prepara asesu administrasaun out-of-band autorizadu. Atualiza software jogu no rekursu; teste mudansa antes produsaun.

Monitoriza jogadór deskonektadu, desempenhu tick/rekursu, CPU host, taxa pakote no largura-banda provedór. Lag bele rezulta husi script ka baze dadus, la’ós necessariamente DDoS. Proxy HTTP ba painel web la proteje automaticamente protokolu jogu hotu.

| Superfísie | Objetivu protesaun |
|---|---|
| Jogu públiku | Filtrajen upstream kompatível protokolu |
| Portál web | HTTPS, CDN/WAF, restrisaun orijen |
| Painel admin | Asesu privadu, MFA, log auditoria |
| Baze dadus | Rede privadu, priviléjiu mínimu, backup |
| Administrasaun | Asesu independente no rekuperasaun testada |

Dokumenta endpoint no dependénsia iha inventáriu privadu, la’ós repositóriu públiku. Koordena teste kapasidade autorizadu ho hosting liuhosi dokumentu hakerek.

### Fonte no leitura tan

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — DDoS Protection for Spectrum](https://developers.cloudflare.com/spectrum/about/ddos-for-spectrum/)

---

<a name="chapter-10"></a>

## 10. Protesaun web no Cloudflare

### Arkitetura
Reverse proxy simu pedidu antes haruka tráfiku selesionadu ba servidor orijen. CDN bele serve konteúdu públiku apropriadu husi cache; WAF avalia pedidu. Kontrolu proteje deit tráfiku ne’ebé liuhosi nia. Cloudflare HTTP reverse proxy normál no produtu proxy TCP/UDP iha limite protokolu no planu diferente. Haree dokumentasaun atual antes deployment.

### Lista verifikasaun
- [ ] Inventaria rejistu DNS no uza proxy ba rejistu web protejidu bainhira apropriadu.
- [ ] Konfigura TLS no autentikasaun orijen ho métodu suportadu.
- [ ] Restrinje entrada orijen ba proxy fiável ka dalan privadu; valida IPv4 no IPv6.
- [ ] Cache konteúdu públiku apropriadu; keta cache pájina privadu ka kredensiál.
- [ ] Reviza regra jere no ajusta limite taxa tuir tráfiku lejítimu no impaktu.
- [ ] Verifika login, checkout, API no monitorizasaun husi kliente autorizadu.
- [ ] Dokumenta rollback emerjénsia no kontaktu apoiu.

Painel seguransa edge hatudu tráfiku mitigadu; log orijen sukat impaktu restante. Aseita header IP kliente deit husi proxy fiável. Evita blokeiu rai/ASN luan hanesan resposta padraun: utilizadór lejítimu bele fahe rede, VPN ka gateway móvel. Konfirma protesaun protokolu jogu no hosting separadamente.

### Fonte no leitura tan

- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)
- [Cloudflare — DDoS Protection for Spectrum](https://developers.cloudflare.com/spectrum/about/ddos-for-spectrum/)
- [Cloudflare — Spectrum protocols per plan](https://developers.cloudflare.com/spectrum/protocols-per-plan/)

---

<a name="chapter-11"></a>

## 11. Linux, Windows Server no rede uma

### Observasaun Linux (lee deit)
Halo iha host rasik autorizadu. Komandu sira la kria tráfiku teste no la muda konfigurasaun.

```bash
ip -s link
ss -s
uptime
free -h
```

Kompara drop interface, rezumu koneksaun, carga no memória ho baseline. Kontadór bele reset depois reboot. Rai log aplikasaun no firewall ho retensaun apropriada; log eventu hotu durante sobrekarga bele halo armazenamentu nakonu.

### Windows Server (lee deit)
Iha sesaun PowerShell autorizada:

```powershell
Get-NetAdapterStatistics
Get-NetTCPConnection | Group-Object State | Select-Object Name,Count
Get-CimInstance Win32_OperatingSystem | Select-Object FreePhysicalMemory
```

Valor memória iha KiB. Performance Monitor bele rejista kontadór CPU, rede no aplikasaun durante tempu. Mantein perfil firewall no garante asesu emerjénsia antes mudansa. Keta kopia regra blokeiu jenériku ba produsaun sem avaliasaun.

### Rede uma
Se ligasaun uma tomak la funsiona, rejista oras, estadu WAN router no ekipamentu afetadu; kontaktu ISP. Rai observasaun antes reboot repetidu. Reviza port forwarding rasik, UPnP no administrasaun remota; desativa buat la nesesáriu. Atualiza firmware, uza password úniku no separa IoT se suporta. Muda IP bele ajuda iha kazu balu maibé la iha garantia. Firewall lokál la bele hadi’a kongestaun upstream. Se iha ameasa, preserva mensajen no relata ba plataforma ka autoridade apropriada.

### Fonte no leitura tan

- [Linux kernel — Interface statistics](https://docs.kernel.org/networking/statistics.html)
- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)

---

<a name="chapter-12"></a>

## 12. Resposta insidente no evidénsia

### Durante insidente
1. Loke ticket privadu, nomeia koordenadór no rejista oras observasaun dahuluk iha UTC.
2. Konfirma impaktu ba utilizadór, fatin no servisu. Halibur estadu provedór, gráfiku ligasaun, erru aplikasaun no mudansa foin lalais.
3. Kontaktu kanal emerjénsia ISP/hosting. Deskreve asset rasik afetadu no sintoma, la halo akuzasaun sem evidénsia.
4. Hili mitigasaun autorizada ho provedór no responsavel. Rejista mudansa, oras, rezultadu no responsavel rollback.
5. Informa utilizadór liuhosi kanal status independente. Keta publika IP internu, log brutu ka identidade suspeitu.
6. Konfirma rekuperasaun ho verifikasaun externa, métrika no relatóriu utilizadór. Hasai kontrolu temporáriu gradualmente se seguru.
7. Halo revizaun sem kulpa no akompaña asaun korektiva.

### Integridade evidénsia
Rai exportasaun orijinál ho seguransa, timezone UTC, oras kolekta, fonte, operadór no ID insidente. Halibur informasaun relevante deit tuir politika aplikável. Kalkula hash ficheiru orijinál no rai separadu; dokumenta asesu no transferénsia kronolojika. Hasai dadus pesoál, token, cookie no enderesu internu husi kópia públika. Hash konfirma integridade ficheiru, la prova konkluzaun.

### Ezemplu severidade
SEV-1: servisu krítiku la disponivel ba ema barak ka impaktu krítiku; ativa lideransa insidente. SEV-2: degradásaun boot ho servisu parsiál; nomeia koordenadór no eskala. SEV-3: impaktu limitadu ka anomalia suspeita sem impaktu signifikativu; monitoriza no investiga. Adapta definisaun ba organizasaun. Haree [modelu](#chapter-14).

### Fonte no leitura tan

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)

---

<a name="chapter-13"></a>

## 13. Laboratóriu offline analiza telemetria

Ezersísiu ida-ne’e **la kria tráfiku rede**. Analiza série sintétika iha [examples/telemetry.csv](../examples/telemetry.csv). Ezemplu reprezenta servisu fiktísiu ho ligasaun 1 Gbit/s. Valor inventadu, la’ós asinatura atake ka dadus medisaun reál.

### Ezekuta
Iha diretóriu prinsipál repositóriu, ho Python 3.10 ka foun liu:

```bash
python tools/analyze_telemetry.py examples/telemetry.csv --capacity-mbps 1000
python -m unittest discover -s tests -v
```

Ferramenta valida timestamp, unidade, valor la negativu no limite persentajen. Kalkula utilizasaun ligasaun no marka sintoma independente. Klasifikasaun presaun rede ka aplikasaun la prova atake.

### Investiga
1. Kompara liña inisiál ho baseline: sinal saida mak muda uluk?
2. Buka intervalu throughput besik kapasidade ho perda aumenta. Tanbasá firewall host tarde ona?
3. Buka presaun aplikasaun ho ligasaun relativamente normál. Métrika orijen saida mak presiza?
4. Identifika rekuperasaun. Evidénsia saida mak presiza antes taka insidente?

### Interpretasaun esperada
Série fiktísia inklui normal, presaun rede, presaun aplikasaun no rekuperasaun. Sintoma hanesan bele akontese durante eventu lejítimu ka falla. Uza ferramenta ba triagem umana, la halo blokeiu automátiku. Troka limiar ezemplu ho valor autorizadu lokal antes uza telemetria reál; hasai dadus pesoál antes fahe.

---

<a name="chapter-14"></a>

## 14. Modelu insidente no lista verifikasaun

### Rejistu insidente
Kopia ba sistema ticket privadu.
| Kampu | Valor |
|---|---|
| ID insidente / severidade | [ID / SEV] |
| Observasaun dahuluk (UTC) | [oras] |
| Servisu rasik afetadu | [servisu / ID asset] |
| Impaktu ba kliente | [sintoma / eskopu] |
| Evidénsia | [link privadu / hash] |
| Suspeita kauza / konfiansa | [ipóteze / la hatene] |
| Koordenadór / ticket provedór | [kontaktu / ID] |
| Mudansa / rollback | [oras / desizaun / responsavel] |
| Konfirmasaun rekuperasaun | [verifikasaun / oras] |
| Asaun tuirmai | [asaun / responsavel / prazu] |

### Mensajen ba provedór
**Asuntu:** Suspeita insidente disponibilidade — husu investigasaun upstream

Bondia, ami administra [servisu / ID konta]. Husi [oras UTC], utilizadór lejítimu hasoru [sintoma]. Observasaun ami-nian: [throughput, perda, erru, eskopu]. Favor konfirma se ita-nia rede observa kongestaun ka mitigasaun, fó rekomendasaun kona-ba protesaun disponivel no fó referénsia ticket. Ami bele fahe evidénsia redatada liuhosi kanal apoiu seguru. Obrigadu.

### Avizu status públiku
Ami investiga degradásaun disponibilidade ne’ebé afeta [servisu públiku]. Ami servisu hamutuk ho provedór infraestrutura. Kauza seidauk konfirmada. Atualizasaun tuirmai: [oras / timezone].

### Lista rekuperasaun
- [ ] Verifikasaun independente disponibilidade pasa.
- [ ] Throughput, perda, laténsia no erru fila ba faixa esperada.
- [ ] Utilizadór konfirma servisu; monitoriza insidente fali.
- [ ] Mudansa temporária revizadu; rollback kompletu ka aseita.
- [ ] Evidénsia rai privadamente no atribui asaun korektiva.
- [ ] Publika rezumu faktu sem atribuisaun la konfirmada se apropriadu.

---

<a name="chapter-15"></a>

## 15. Étika, autorizasaun no kontestu legál

Perturba servisu ema seluk sem autorizasaun bele halo prejuízu reál no viola lei kriminál, kontratu no politika utilizasaun. Iha Alemaña, perturbasaun intensionál no signifikativa bele tuur iha § 303b StGB (sabotajen informátika), depende faktu. Jurisdisaun seluk, inklui Timor-Leste, iha lei rasik. Projetu ida-ne’e la interpreta lei kriminál Timor-Leste; ba pergunta espesífika, konsulta jurista kualifikadu lokál.

### Autorizasaun
- [ ] Permisaun hakerek husi na’in asset no provedór afetadu.
- [ ] Eskopu, objetivu aprovadu, métodu no limite impaktu definidu.
- [ ] Janela manutensaun, kontaktu responsavel no mekanizmu atu para kedas.
- [ ] Protesaun ba ema terseiru, infraestrutura partillada no utilizadór produsaun.
- [ ] Dokumenta rezultadu no limpeza. Keta teste liu eskopu konkordadu.

Ba peskiza públika uza dadus offline, kazu fiktísiu no simulasaun izolada. Evita halibur kredensiál, dadus pesoál ka tráfiku ema seluk. Respeita kontratu no politika divulgasaun. Se simu ameasa, preserva evidénsia no relata ba plataforma, provedór no autoridade apropriada; keta halo vingansa.

Objetivu edukasionál no defensivu la fó autorizasaun. Projetu la afirma ligasaun ho autoridade, governu ka forneseedór. Informasaun jerál, la’ós konsellu jurídiku.

### Fonte no leitura tan

- [Germany — § 303b StGB (Computersabotage)](https://www.gesetze-im-internet.de/stgb/__303b.html)
- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)

---

<a name="chapter-16"></a>

## 16. Estudu kazu fiktísiu

Kazu ezersísiu sira inventadu, la deskreve vítima reál.

### A — Servidor jogu lakon koneksaun
Jogadór husi rede oioin deskonekta. CPU host normál; edge provedór hatudu dalan nakonu no perda pakote. Koordenadór loke ticket, konfirma protesaun protokolu jogu no fahe oras no gráfiku privadamente. Servisu di’ak fali depois provedór halo asaun. Lisaun: CPU normál la elimina kongestaun upstream.

### B — Aplikasaun web neineik
Pedidu neineik no erru aumenta, largura-banda normál. Pool baze dadus nakonu. Release foun muda query. Responsavel halo rollback release no reviza cache no limite dependénsia. Lisaun: falla servidor bele hanesan DDoS L7; investiga kauza alternativa.

### C — Rede uma ho laténsia aas
Família relata laténsia aas durante jogu. WAN router nakonu tanba cloud backup planeadu husi ekipamentu família. Para backup ho autorizasaun halo servisu di’ak fali. Lisaun: kompara observasaun kliente, router no provedór antes dehan atake.

### D — Sintoma oioin
Empreza observa eventu mitigasaun upstream no erru login aumenta. Lider insidente koordena rekuperasaun rede no atribui revizaun autentikasaun separadamente. Rai log no fó avizu faktu sem akuza ema. Lisaun: disponibilidade no seguransa konta presiza atensaun hamutuk.

Ba kada kazu, hakerek ipóteze, observasaun rua ne’ebé apoia, kauza alternativa ida, responsavel no kritériu rekuperasaun. Keta inventa identidade atakadór.

---

<a name="chapter-17"></a>

## 17. FAQ no glosáriu

### Pergunta
**IP públiku katak hau hetan hack ona?** Lae. Enderesu bele asesível no presiza kontrolu expozisaun, maibé la prova kompromisu.

**Hau bele blokeia IP maliziozu hotu?** Lista fonte la kompletu no bele inklui IP partilladu ka falsifikadu. Uza mitigasaun provedór no kontrolu espesífiku bazeia ba evidénsia.

**Servidor lalais prevene DDoS?** Bele aumenta kapasidade lokál, la aumenta kapasidade upstream.

**VPN ka CDN proteje servisu hotu?** Lae. Depende dalan tráfiku, protokolu, konfigurasaun no kapasidade.

**Tráfiku aas sempre maliziozu?** Lae. Promosaun, atualizasaun, backup no bug bele kria piku.

**Hau tenke perturba fonte ne’ebé observa?** Lae. Relata no koordena liuhosi kanal autorizadu.

### Glosáriu
| Termu | Definisaun |
|---|---|
| ASN | Númeru identifika sistema routing autónomu |
| Anycast | Enderesu servisu hanesan anunsia husi fatin rede barak |
| Baseline | Komportamentu esperadu iha kondisaun normál |
| bps / pps / rps | Bit, pakote ka pedidu kada segundu |
| CDN | Rede distribuída ba entrega konteúdu |
| DDoS | Denial of Service distribuídu |
| Edge / orijen | Infraestrutura oin / backend konteúdu |
| ICMP | Protokolu kontrolu no diagnóstiku IP |
| MFA | Autentikasaun ho fatór múltiplu |
| p95 | Persentil 95 |
| Scrubbing | Filtra tráfiku la desejadu iha rede ho kapasidade |
| SLO | Objetivu nivel servisu |
| Upstream | Rede ka provedór antes ligasaun lokál |
| WAF | Firewall aplikasaun web |
| UTC | Tempu Universál Koordenadu |

---

<a name="chapter-18"></a>

## 18. Preparasaun no melloramentu kontinuu

### Antes problema
- [ ] Identifika servisu krítiku, responsavel, dependénsia no tempu falla tolerável.
- [ ] Konfirma protokolu, família enderesu no IP protejidu ho provedór.
- [ ] Define SLO negósiu no limiar tékniku bazeia ba medisaun.
- [ ] Prepara kontaktu emerjénsia privadu, asesu ticket, pájina status no administrasaun out-of-band.
- [ ] Garante backup/restore, retensaun monitorizasaun, MFA, atualizasaun no priviléjiu mínimu.
- [ ] Teste rollback no rekuperasaun iha ambiente autorizadu; dokumenta hakerek.

### Ezersísiu tabletop
Moderadór fó timeline insidente fiktísia. Ekipa pratika klasifika impaktu, husu dadus provedór, aprova mitigasaun, atualiza utilizadór no determina kritériu rekuperasaun. La kria tráfiku rede. Iha desizaun ida-idak husu: saida mak hatene, saida mak seidauk klaru, sé iha autoridade no efeitu saida mak aseitável?

### Siklu melloramentu
Verifika kobertura provedór no inventáriu servisu regularmente; atualiza kontaktu depois mudansa ekipa. Depois insidente, sukat tempu deteksaun, eskalasaun, rekuperasaun, disponibilidade no impaktu alerta falsu. Uza métrika ba melloramentu, la atribui kulpa. Rejista asaun ho responsavel no prazu no valida evidénsia.

Ezemplu: “Responsavel hosting sei konfirma protesaun tráfiku jogu IPv6 no dokumenta eskalasaun iha runbook privadu.” Kritériu kompletu: resposta provedór ho data no entrada inventáriu revizadu.

Matadalan mak baze, la’ós sertifikasaun ka garantia disponibilidade. Avalia arkitetura tuir kontratu reál, ameasa no limitasaun operasionál.

### Fonte no leitura tan

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — DDoS Protection for Spectrum](https://developers.cloudflare.com/spectrum/about/ddos-for-spectrum/)

---

<a name="chapter-19"></a>

## 19. Análize: kongestaun kamada rede

### Akompaña pontu kapasidade
Edge provedór, ligasaun asesu, switch virtuál, NIC ka dalan encaminhamentu bele to’o limite kapasidade independentemente. Prosesamentu pakote bele sai limite maski taxa bit moderadu. Kontadór interface bele hatudu deit tráfiku depois filtru, la’ós entrada hotu. Kompara medisaun provedór no kliente iha janela UTC no intervalu hanesan.

| Sinal | Interpretasaun posível |
|---|---|
| Entrada provedór boot, orijen ki’ik | Filtrajen upstream, drop ka kongestaun |
| Perda aas iha protokolu barak | Problema kapasidade partilladu |
| Host simu tráfiku, aplikasaun estável | Filtrajen bele efetivu; kontinua observa |
| Rede ida deit la to’o servisu | Problema peering, routing ka kliente |

### Proteje komunikasaun lejítima
ICMP suporta diagnóstiku no funsaun rede esensiál; blokeiu jerál bele kria falla, liuliu IPv6. Dezenha filtru tuir funsaun protokolu no nesesidade verifikada. Preserva asesu monitorizasaun no husu rezumu mitigasaun provedór, la depende deit ba kontadór host ida.

Se infraestrutura fahe ligasaun ho kliente seluk, koordena ho provedór antes muda routing. Dokumenta se medida preserva ka sakrifika disponibilidade endpoint.

### Fonte no leitura tan

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Linux kernel — Interface statistics](https://docs.kernel.org/networking/statistics.html)

---

<a name="chapter-20"></a>

## 20. Análize: transporte no presaun sesaun

Jestaun koneksaun TCP presiza rekursu iha kliente, servidor no ekipamentu intermediáriu. Durante sobrekarga, sesaun inkompletu, retransmisaun no sinal backlog bele aumenta. UDP la iha handshake TCP maibé aplikasaun no ekipamentu seguransa bele rai estadu rasik.

| Observasaun | Verifika antes desizaun |
|---|---|
| Sesaun TCP inkompletu barak | Kontadór edge, taxa kompleta, disponibilidade lejítima |
| Koneksaun estabelecida aumenta | Kresimentu utilizadór, keep-alive, worker |
| Drop UDP aumenta | Filtrajen provedór, ligasaun, saúde jogu/voz |
| Tabela koneksaun besik limite | Estadu firewall/load balancer no demanda piku normál |

### Dezeñu defensivu
Uza protesaun koneksaun suportada no fila ho dimensaun apropriada, la uza valor tuning la dokumentadu. Reviza timeout idle no pedidu tuir nesesidade aplikasaun. Limita workload independente separadamente atu servisu ida la konsome tabela tomak. Monitoriza rekursu firewall no prepara administrasaun independente se bele. Filtrajen transporte provedór importante se to’o limite prosesamentu pakote ka ligasaun.

Bainhira kompara estadu, konsidera NAT, load balancer, diferensa protokolu no amostragem. Kontajen estadu mesak la prova intensaun atake.

### Fonte no leitura tan

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---

<a name="chapter-21"></a>

## 21. Análize: disponibilidade aplikasaun no DNS

Presaun aplikasaun dala barak hatudu laténsia naruk, pool worker nakonu, timeout baze dadus ka erru barak. Aplikasaun bele lakon rekursu maski la iha piku tráfiku boot. Ba DNS, separa rezolusaun rekursiva, DNS autoritativu no kliente; falla rezolusaun bele halo website saudável parese offline.

### Kontrolu tuir komponente
| Komponente | Kontrolu | Verifikasaun |
|---|---|---|
| Edge | WAF jere, limite espesífiku | Utilizasaun lejítima funsiona |
| Cache | Politika cache públiku apropriada | Dadus privadu la fahe entre utilizadór |
| Worker | Fila limitadu, rekursu justu | Resposta no rejeisaun |
| Baze dadus | Limite pool, índise, monitorizasaun query | Tempu hein menus sem erru |
| DNS | Servisu autoritativu reziliente, monitorizasaun | Fatin oioin rezolve loos |

Ajusta tamañu máximu pedidu, timeout no validasaun tuir nesesidade aplikasaun; uza limite kada konta se identidade autentikada disponivel. Pedidu repetidu husi kliente lejítimu bele halo sobrekarga; uza exponential backoff ho jitter tuir kliente suporta. Monitoriza rollout no halo rollback se iha regresu.

Keta identifika utilizadór abuzivu deit tuir user agent ka nasaun fonte. Reviza rezultadu pedidu, padraun lejítimu no impaktu alerta falsu. Keta publika parámetru URL brutu, token sesaun ka identifikadór pesoál husi log.

### Fonte no leitura tan

- [CISA / FBI / MS-ISAC — Understanding and Responding to DDoS Attacks](https://www.cisa.gov/sites/default/files/publications/understanding-and-responding-to-ddos-attacks_508c.pdf)
- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)

---
