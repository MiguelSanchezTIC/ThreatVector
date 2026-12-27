# Protesaun web no Cloudflare

[Índise](README.md) · [Kotuk](09-hosting-and-fivem.md) · [Oin](11-host-and-home.md)

[English](../en/10-web-cloudflare.md) · [Deutsch](../de/10-web-cloudflare.md) · [Tetun](../tet/10-web-cloudflare.md)

## Arkitetura
Reverse proxy simu pedidu antes haruka tráfiku selesionadu ba servidor orijen. CDN bele serve konteúdu públiku apropriadu husi cache; WAF avalia pedidu. Kontrolu proteje deit tráfiku ne’ebé liuhosi nia. Cloudflare HTTP reverse proxy normál no produtu proxy TCP/UDP iha limite protokolu no planu diferente. Haree dokumentasaun atual antes deployment.

## Lista verifikasaun
- [ ] Inventaria rejistu DNS no uza proxy ba rejistu web protejidu bainhira apropriadu.
- [ ] Konfigura TLS no autentikasaun orijen ho métodu suportadu.
- [ ] Restrinje entrada orijen ba proxy fiável ka dalan privadu; valida IPv4 no IPv6.
- [ ] Cache konteúdu públiku apropriadu; keta cache pájina privadu ka kredensiál.
- [ ] Reviza regra jere no ajusta limite taxa tuir tráfiku lejítimu no impaktu.
- [ ] Verifika login, checkout, API no monitorizasaun husi kliente autorizadu.
- [ ] Dokumenta rollback emerjénsia no kontaktu apoiu.

Painel seguransa edge hatudu tráfiku mitigadu; log orijen sukat impaktu restante. Aseita header IP kliente deit husi proxy fiável. Evita blokeiu rai/ASN luan hanesan resposta padraun: utilizadór lejítimu bele fahe rede, VPN ka gateway móvel. Konfirma protesaun protokolu jogu no hosting separadamente.

## Fonte no leitura tan

- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)
- [Cloudflare — DDoS Protection for Spectrum](https://developers.cloudflare.com/spectrum/about/ddos-for-spectrum/)
- [Cloudflare — Spectrum protocols per plan](https://developers.cloudflare.com/spectrum/protocols-per-plan/)

---

[Índise](README.md) · [Kotuk](09-hosting-and-fivem.md) · [Oin](11-host-and-home.md)
