# Offline telemetry analysis lab

[Contents](README.md) · [Previous](12-incident-response.md) · [Next](14-templates.md)

[English](../en/13-offline-lab.md) · [Deutsch](../de/13-offline-lab.md) · [Tetun](../tet/13-offline-lab.md)

This exercise creates **no network traffic**. It analyzes the synthetic series in [examples/telemetry.csv](../../examples/telemetry.csv). The example represents a fictional service with a 1 Gbit/s link. Values are intentionally invented, not signatures or measured attack data.

## Run
From the repository root with Python 3.10+:

```bash
python tools/analyze_telemetry.py examples/telemetry.csv --capacity-mbps 1000
python -m unittest discover -s tests -v
```

The analyzer checks timestamps, units, non-negative values and percentage ranges. It computes link utilization and labels multiple independent symptoms. It reports periods of network pressure or application pressure; neither label is a verdict that an attack happened.

## Investigate
1. Compare early rows with the baseline: which signals changed first?
2. Find intervals where throughput approaches the declared link capacity while loss increases. Why would a host firewall be too late?
3. Find application pressure with a comparatively normal link. Which origin metrics would you request?
4. Find the recovery interval. What other evidence is needed before declaring the incident closed?

## Expected interpretation
The fictional sample contains normal service, network-pressure and application-pressure intervals, then recovery. Similar symptoms could occur during a legitimate event or failure. Use the script as a starting point for human triage, never as an automated blocking decision. Replace demonstration thresholds with approved site-specific thresholds before using real telemetry; remove personal data before sharing outputs.

---

[Contents](README.md) · [Previous](12-incident-response.md) · [Next](14-templates.md)
