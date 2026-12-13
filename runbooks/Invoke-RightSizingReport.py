#!/usr/bin/env python3
"""Generates a right-sizing recommendation summary from Azure Advisor Cost recommendations."""

import json
import subprocess
import sys


def main() -> int:
    cmd = ["az", "advisor", "recommendation", "list", "--category", "Cost", "--output", "json"]
    raw = subprocess.check_output(cmd, text=True)
    recommendations = json.loads(raw)

    print(f"Total Cost Recommendations: {len(recommendations)}")
    for rec in recommendations:
        props = rec.get("extendedProperties", {})
        savings = props.get("annualSavingsAmount", "0")
        resource = rec.get("impactedValue", "unknown")
        problem = rec.get("shortDescription", {}).get("problem", "")
        print(f"- {resource} | Est. Annual Savings: ${savings} | {problem}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
