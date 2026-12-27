# DDoS Intelligence

**Understand denial of service. Protect infrastructure. Respond with evidence.**

A multilingual, independent cybersecurity handbook for server owners, network administrators, developers and learners. It explains DDoS mechanisms, their operational impact, detection and practical mitigation — from residential connections to dedicated servers and FiveM.

[English](docs/en/README.md) · [Deutsch](docs/de/README.md) · [Tetun (Timor-Leste)](docs/tet/README.md)

## Choose your language

| Language | Full handbook |
|---|---|
| English | [Read the English documentation](docs/en/README.md) |
| Deutsch | [Deutsches Handbuch öffnen](docs/de/README.md) |
| Tetun | [Lee matadalan iha Tetun](docs/tet/README.md) |

All three editions cover the same chapters. The Tetun edition retains common technical English terms and is an initial translation intended for community review.

## Topics

- **Foundations:** availability, networking, exposure, attack categories, botnets, spoofing and reflection.
- **Analysis:** baselines, telemetry, diagnosis, network-layer, transport-layer and application-layer pressure.
- **Defense:** upstream mitigation, Cloudflare, hosting, VPS, dedicated servers, FiveM, Linux, Windows Server and home networks.
- **Operations:** incident response, evidence, checklists, provider communication, lawful authorization, fictional cases and preparedness.
- **Practice:** an offline synthetic-telemetry lab with a tested standard-library Python analyzer.

## Start the offline lab

Python 3.10 or later; no third-party packages required.

```bash
python tools/analyze_telemetry.py examples/telemetry.csv --capacity-mbps 1000
python -m unittest discover -s tests -v
python tools/check_docs.py
```

The analyzer only reads a local CSV. It does not send requests, scan networks or apply firewall rules. Its labels are operational hypotheses, not proof of an attack.

## Community

- [Contribution guidelines](CONTRIBUTING.md)
- [Security policy](SECURITY.md)
- [Code of conduct](CODE_OF_CONDUCT.md)
- [Disclaimer](DISCLAIMER.md)
- [License](LICENSE)
- [Sources](SOURCES.md)
- [Release notes](CHANGELOG.md)

This is an independent educational project, not affiliated with any government, authority, vendor or game developer. No public target lists, attack tools or real victim data are included. Only test with explicit authorization; follow applicable law and provider terms.
