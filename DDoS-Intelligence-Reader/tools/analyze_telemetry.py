#!/usr/bin/env python3
"""Offline, non-networked triage of aggregate telemetry, not attack attribution."""
from __future__ import annotations

import argparse
import csv
import json
import math
from dataclasses import dataclass, asdict
from datetime import datetime
from pathlib import Path

FIELDS = (
    "timestamp_utc", "inbound_mbps", "packet_loss_pct",
    "p95_latency_ms", "http_5xx_pct", "cpu_pct",
)


@dataclass(frozen=True)
class Sample:
    timestamp_utc: str
    inbound_mbps: float
    packet_loss_pct: float
    p95_latency_ms: float
    http_5xx_pct: float
    cpu_pct: float


@dataclass(frozen=True)
class Thresholds:
    """Example thresholds; calibrate to approved site baselines."""
    capacity_mbps: float
    utilization_pct: float = 85.0
    loss_pct: float = 2.0
    latency_ms: float = 300.0
    error_pct: float = 5.0
    cpu_pct: float = 85.0

    def __post_init__(self):
        if not math.isfinite(self.capacity_mbps) or self.capacity_mbps <= 0:
            raise ValueError("capacity_mbps must be finite and positive")
        if not math.isfinite(self.latency_ms) or self.latency_ms <= 0:
            raise ValueError("latency_ms must be finite and positive")
        for field in ("utilization_pct", "loss_pct", "error_pct", "cpu_pct"):
            value = getattr(self, field)
            if not math.isfinite(value) or not 0 < value <= 100:
                raise ValueError(f"{field} must be in (0, 100]")


def read_samples(path: Path) -> list[Sample]:
    samples: list[Sample] = []
    previous: datetime | None = None
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.DictReader(stream)
        if tuple(reader.fieldnames or ()) != FIELDS:
            raise ValueError(f"CSV header must be: {','.join(FIELDS)}")
        for lineno, row in enumerate(reader, 2):
            try:
                if None in row or any(row[field] is None for field in FIELDS):
                    raise ValueError("missing or extra field")
                stamp = row["timestamp_utc"]
                time = datetime.fromisoformat(stamp.replace("Z", "+00:00"))
                if time.utcoffset() is None or time.utcoffset().total_seconds() != 0:
                    raise ValueError("timestamp must specify UTC")
                if previous is not None and time <= previous:
                    raise ValueError("timestamps must strictly increase")
                values = [float(row[field]) for field in FIELDS[1:]]
                if any(not math.isfinite(v) or v < 0 for v in values):
                    raise ValueError("metrics must be finite and non-negative")
                if any(values[i] > 100 for i in (1, 3, 4)):
                    raise ValueError("percentage must not exceed 100")
                samples.append(Sample(stamp, *values))
                previous = time
            except (TypeError, ValueError) as exc:
                raise ValueError(f"line {lineno}: {exc}") from exc
    if not samples:
        raise ValueError("CSV contains no samples")
    return samples


def analyze(sample: Sample, thresholds: Thresholds) -> dict:
    utilization = sample.inbound_mbps / thresholds.capacity_mbps * 100
    signals = {
        "high_utilization": utilization >= thresholds.utilization_pct,
        "high_loss": sample.packet_loss_pct >= thresholds.loss_pct,
        "high_latency": sample.p95_latency_ms >= thresholds.latency_ms,
        "high_http_errors": sample.http_5xx_pct >= thresholds.error_pct,
        "high_cpu": sample.cpu_pct >= thresholds.cpu_pct,
    }
    network = signals["high_utilization"] and signals["high_loss"]
    application = signals["high_latency"] and (
        signals["high_http_errors"] or signals["high_cpu"]
    )
    if network and application:
        label = "combined_pressure"
    elif network:
        label = "network_pressure"
    elif application:
        label = "application_pressure"
    elif any(signals.values()):
        label = "isolated_signal"
    else:
        label = "within_example_thresholds"
    return {
        **asdict(sample),
        "link_utilization_pct": round(utilization, 2),
        "classification": label,
        "signals": [name for name, active in signals.items() if active],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", type=Path)
    parser.add_argument("--capacity-mbps", required=True, type=float)
    parser.add_argument("--utilization-pct", type=float, default=85.0)
    parser.add_argument("--loss-pct", type=float, default=2.0)
    parser.add_argument("--latency-ms", type=float, default=300.0)
    parser.add_argument("--error-pct", type=float, default=5.0)
    parser.add_argument("--cpu-pct", type=float, default=85.0)
    parser.add_argument("--json", action="store_true", help="print JSON to stdout")
    args = parser.parse_args()
    try:
        limits = Thresholds(
            args.capacity_mbps, args.utilization_pct, args.loss_pct,
            args.latency_ms, args.error_pct, args.cpu_pct,
        )
        results = [analyze(sample, limits) for sample in read_samples(args.csv_file)]
    except (OSError, ValueError, csv.Error) as exc:
        parser.error(str(exc))
    notice = "Illustrative triage only; labels do not establish attack intent."
    if args.json:
        print(json.dumps({"notice": notice, "thresholds": asdict(limits),
                          "samples": results}, indent=2))
    else:
        print(notice)
        print(f"{'Timestamp (UTC)':<27} {'Link %':>8}  Classification")
        for row in results:
            print(f"{row['timestamp_utc']:<27} {row['link_utilization_pct']:>8.1f}  "
                  f"{row['classification']} ({', '.join(row['signals']) or 'none'})")


if __name__ == "__main__":
    main()
