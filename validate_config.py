"""Compare a device configuration export with a required baseline."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def compare(expected: object, actual: object, path: str = "") -> list[str]:
    findings: list[str] = []
    if isinstance(expected, dict):
        if not isinstance(actual, dict):
            return [f"{path or 'configuration'}: expected an object"]
        for key, expected_value in expected.items():
            child = f"{path}.{key}" if path else key
            if key not in actual:
                findings.append(f"{child}: missing")
            else:
                findings.extend(compare(expected_value, actual[key], child))
    elif isinstance(expected, list):
        missing = [value for value in expected if value not in actual]
        if missing:
            findings.append(f"{path}: missing required value(s) {missing}")
    elif expected != actual:
        findings.append(f"{path}: expected {expected!r}, found {actual!r}")
    return findings


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("baseline", type=Path)
    parser.add_argument("device_config", type=Path)
    args = parser.parse_args()
    baseline = json.loads(args.baseline.read_text(encoding="utf-8"))
    device = json.loads(args.device_config.read_text(encoding="utf-8"))
    findings = compare(baseline, device)
    print(f"Device: {device.get('hostname', 'unknown')} | Findings: {len(findings)}")
    for finding in findings:
        print(f"- {finding}")
    if not findings:
        print("- Configuration matches the required baseline.")


if __name__ == "__main__":
    main()
