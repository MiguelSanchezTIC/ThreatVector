# Expozisaun IP no privasidade

[Índise](README.md) · [Kotuk](02-network-fundamentals.md) · [Oin](04-attack-taxonomy.md)

[English](../en/03-ip-exposure.md) · [Deutsch](../de/03-ip-exposure.md) · [Tetun](../tet/03-ip-exposure.md)

Servisu públiku presiza enderesu ne’ebé asesível. IP públiku la’ós password no la hatudu automaticamente identidade ka fatin ezatu ema nian. Maibé asesu diretu bele lori tráfiku ba rede la liuhosi proxy ne’ebé planeadu. IP rezidensiál bele muda; Carrier NAT halo atribuisaun difísil.

## Inventáriu expozisaun rasik
- Reviza rejistu DNS zona rasik, painel hosting, atribuisaun IPv4/IPv6 no politika tama.
- Dokumenta servisu públiku, servisu proxy deit no servisu administrasaun privadu.
- Reviza konfigurasaun P2P, screenshot, log no repositóriu públiku ba informasaun rasik ne’ebé la presiza publika.
- Konfirma se aplikasaun protejida iha asesu diretu públiku. Valida restrisaun iha deployment rasik ka ho ferramenta provedór autorizadu.

Proteje servidor orijen web ho koneksaun autentikada ka restrita. Se IP orijen sai públiku, koordena mudansa enderesu ho provedór no atualiza monitorizasaun no lista permisaun. Muda IP mesak la resolvu kauza.

## Limitasaun
VPN bele muda IP visível ba koneksaun balu, maibé la proteje ligasaun lokál ne’ebé nakonu ona. La iha garantia anonimatu. Keta akuza ema ida bazeia deit ba IP.

## Fonte no leitura tan

- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)
- [Cloudflare — DDoS Protection for Spectrum](https://developers.cloudflare.com/spectrum/about/ddos-for-spectrum/)

---

[Índise](README.md) · [Kotuk](02-network-fundamentals.md) · [Oin](04-attack-taxonomy.md)
