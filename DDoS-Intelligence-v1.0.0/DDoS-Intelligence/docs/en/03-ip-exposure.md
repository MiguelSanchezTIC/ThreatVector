# IP exposure and privacy

[Contents](README.md) · [Previous](02-network-fundamentals.md) · [Next](04-attack-taxonomy.md)

[English](../en/03-ip-exposure.md) · [Deutsch](../de/03-ip-exposure.md) · [Tetun](../tet/03-ip-exposure.md)

Public services need reachable addresses. A public IP is not a password and does not by itself reveal a person's exact identity or location. However, direct exposure can allow unwanted traffic to reach a network without the intended proxy. Residential addresses may change; shared carrier NAT can make IP-based attribution unreliable.

## Inventory your own exposure
- Review DNS records in zones you administer, hosting panels, IPv4 and IPv6 assignments, and ingress policies.
- Document which services are public on purpose, which are proxy-only, and which belong on a private management network.
- Review peer-to-peer settings, screenshots, logs and public repository files for your own unnecessarily published information.
- Check whether a proxy-covered application has a separate direct public route. Confirm restrictions using your authorized deployment or provider validation tools.

Keep web origins behind authenticated or restricted connections where possible. If an origin address was exposed, coordinate any address change with the provider and update monitoring and allowlists. Moving IPs without fixing the exposure is not a durable solution.

## Limits
A VPN may change the apparent address for some connections but cannot protect an already overloaded local access link. Do not promise anonymity. Never identify or accuse a person solely from a network address.

## Sources and further reading

- [Cloudflare — What is a DDoS attack?](https://developers.cloudflare.com/learning-paths/prevent-ddos-attacks/concepts/ddos-attacks/)
- [Cloudflare — DDoS Protection for Spectrum](https://developers.cloudflare.com/spectrum/about/ddos-for-spectrum/)

---

[Contents](README.md) · [Previous](02-network-fundamentals.md) · [Next](04-attack-taxonomy.md)
