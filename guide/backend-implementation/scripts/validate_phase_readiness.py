#!/usr/bin/env python3
"""Validate plan readiness before @backend-implementation.
Usage: python validate_phase_readiness.py --plan PATH [--phase N]
Exit 0 ready; 1 missing; 2 file error."""
import argparse, re, sys
from pathlib import Path

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--plan", required=True, type=Path)
    p.add_argument("--phase", type=int, default=None)
    a = p.parse_args()
    if not a.plan.is_file():
        print("ERROR: plan not found", file=sys.stderr); return 2
    text = a.plan.read_text(encoding="utf-8")
    low = text.lower()
    missing = []
    if "in scope" not in low and "in scope" not in low.replace("inscope", "in scope"):
        if "phạm vi" not in low:
            missing.append("In scope (§1)")
    if "definition of done" not in low and "dod" not in low:
        missing.append("Definition of Done")
    if a.phase is not None and not re.search(rf"phase\s*{a.phase}\b", text, re.I):
        missing.append(f"Phase {a.phase} section")
    if missing:
        print("NOT READY:", "; ".join(missing), file=sys.stderr); return 1
    msg = f"OK: plan ready" + (f" for phase {a.phase}" if a.phase else "")
    print(msg); return 0
if __name__ == "__main__": sys.exit(main())
