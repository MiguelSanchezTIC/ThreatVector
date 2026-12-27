# Web protection and Cloudflare

[Contents](README.md) · [Previous](09-hosting-and-fivem.md) · [Next](11-host-and-home.md)

[English](../en/10-web-cloudflare.md) · [Deutsch](../de/10-web-cloudflare.md) · [Tetun](../tet/10-web-cloudflare.md)

## Design
A reverse proxy receives requests before forwarding selected traffic to an origin. A CDN can serve eligible cached content; a WAF can evaluate requests. These controls are valuable for websites, but only traffic passing through them is covered. Cloudflare's standard HTTP reverse proxy and its TCP/UDP proxy offerings have different protocol and product boundaries. Check the current plan documentation before deployment.

## Deployment checklist
- [ ] Inventory intended DNS records and ensure covered web records use the proxy when appropriate.
- [ ] Configure origin TLS and authentication using supported methods.
- [ ] Restrict origin inbound paths to the expected trusted proxy or private transport; verify both IPv4 and IPv6.
- [ ] Set cache policies for safe public content; never unintentionally cache private pages or credentials.
- [ ] Review managed rules and tune rate limits based on legitimate traffic and user impact.
- [ ] Verify login, checkout, APIs and monitoring from authorized clients.
- [ ] Document emergency rollback and support contacts.

Use the edge security dashboard to see mitigated traffic and origin logs to measure remaining impact. Preserve the client-IP field only when it is inserted by a trusted proxy; never treat an arbitrary forwarded header as reliable. Avoid broad country/ASN blocks as a default solution: legitimate users may share provider networks, VPNs or mobile gateways. For games, confirm actual supported services and upstream host protection separately.

## Sources and further reading

- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)
- [Cloudflare — DDoS Protection for Spectrum](https://developers.cloudflare.com/spectrum/about/ddos-for-spectrum/)
- [Cloudflare — Spectrum protocols per plan](https://developers.cloudflare.com/spectrum/protocols-per-plan/)

---

[Contents](README.md) · [Previous](09-hosting-and-fivem.md) · [Next](11-host-and-home.md)
