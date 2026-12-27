# DDoS Intelligence — Reader Edition

A compact presentation of the same complete 21-chapter cybersecurity handbook, organized as one continuous Markdown document per language.

- [English — full handbook](handbooks/en.md)
- [Deutsch — vollständiges Handbuch](handbooks/de.md)
- [Tetun (Timor-Leste) — matadalan kompletu](handbooks/tet.md)

The Tetun technical translation is an initial community-review edition. All examples are fictional. This independent educational project covers defensive network security, DDoS impact, diagnostics, mitigation, hosting and incident response. It contains no traffic-generating attack tools.

## Offline lab

Python 3.10+ and the standard library only.

```bash
python tools/analyze_telemetry.py examples/telemetry.csv --capacity-mbps 1000
python -m unittest discover -s tests -v
python tools/check_reader.py
```

[Sources](SOURCES.md) · [License](LICENSE) · [Contributing](CONTRIBUTING.md) · [Security](SECURITY.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [Disclaimer](DISCLAIMER.md)
