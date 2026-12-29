#!/usr/bin/env python3
"""Run the NEXORA offline harness validation and Harness² deterministic demo."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "docs" / "NEXORA_AGENT_PROFILE.md"
PLAN = ROOT / "docs" / "NEXORA_HARNESS2_PLAN.md"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--k", type=int, default=2, help="Harness² demo recursion budget")
    parser.add_argument("--output", default="runs/nexora", help="Output directory")
    args = parser.parse_args()
    if args.k < 1:
        parser.error("--k must be at least 1")

    required = [
        "# NEXORA AI",
        "## 2. Authority and approval gates",
        "## 3. Truthfulness and evidence",
        "## 4. Eight harness components",
        "## 5. Standard task protocol",
        "## 6. Quality rubric",
        "## 7. Phone-first and cost policy",
    ]
    if not PROFILE.is_file() or not PLAN.is_file():
        print("BLOCKED: NEXORA profile or integration plan is missing.", file=sys.stderr)
        return 2

    profile_text = PROFILE.read_text(encoding="utf-8")
    missing = [section for section in required if section not in profile_text]
    if missing:
        print("BLOCKED: profile validation failed: " + ", ".join(missing), file=sys.stderr)
        return 2

    output = (ROOT / args.output).resolve()
    output.mkdir(parents=True, exist_ok=True)
    command = [
        sys.executable, "-m", "harness2.cli.demo",
        "--output", str(output), "--k", str(args.k),
    ]
    print("NEXORA offline mode: profile checks passed.")
    print("Running deterministic Harness² demo (no model/API credentials required).")
    result = subprocess.run(command, cwd=ROOT, check=False)
    report = {
        "system": "NEXORA AI / Harness² offline mode",
        "timestamp_utc": datetime.now(timezone.utc).isoformat(),
        "profile_validation": "passed",
        "execution_mode": "deterministic_demo",
        "model_backed": False,
        "k": args.k,
        "output_directory": str(output.relative_to(ROOT)),
        "demo_exit_code": result.returncode,
        "live_agent_status": "not_connected_to_model_executor",
    }
    (output / "nexora_status.json").write_text(
        json.dumps(report, indent=2) + "\n", encoding="utf-8"
    )
    print(json.dumps(report, indent=2))
    return result.returncode


if __name__ == "__main__":
    raise SystemExit(main())
