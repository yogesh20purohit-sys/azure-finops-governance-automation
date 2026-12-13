#!/usr/bin/env python3
"""Detects daily Azure spend anomalies against a rolling baseline using Azure Cost Management CLI/API output."""

import argparse
import json
import statistics
import subprocess
import sys


def fetch_daily_costs(subscription_id: str) -> list[float]:
    cmd = [
        "az", "consumption", "usage", "list",
        "--subscription", subscription_id,
        "--top", "30",
        "--output", "json",
    ]
    output = subprocess.check_output(cmd, text=True)
    records = json.loads(output)
    return [float(item.get("pretaxCost", 0.0)) for item in records if item.get("pretaxCost") is not None]


def detect_anomalies(costs: list[float], threshold_pct: float) -> tuple[float, float, bool]:
    if len(costs) < 2:
        return 0.0, 0.0, False
    baseline = statistics.mean(costs[:-1])
    latest = costs[-1]
    pct_diff = ((latest - baseline) / baseline * 100.0) if baseline > 0 else 0.0
    return baseline, latest, pct_diff > threshold_pct


def main() -> int:
    parser = argparse.ArgumentParser(description="Azure FinOps daily spend anomaly detector.")
    parser.add_argument("--subscription-id", required=True)
    parser.add_argument("--threshold-pct", type=float, default=25.0)
    args = parser.parse_args()

    costs = fetch_daily_costs(args.subscription_id)
    baseline, latest, is_anomaly = detect_anomalies(costs, args.threshold_pct)
    print(f"Baseline: ${baseline:.2f} | Latest: ${latest:.2f} | Anomaly: {is_anomaly}")
    return 2 if is_anomaly else 0


if __name__ == "__main__":
    sys.exit(main())
