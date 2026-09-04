#!/usr/bin/env python3
"""Compare git changed files vs plan. Usage: python check_scope_drift.py --plan plan.md"""
import argparse, re, subprocess, sys
from pathlib import Path

def git_changed(base):
    r = subprocess.run(["git","diff","--name-only",base], capture_output=True, text=True)
    if r.returncode != 0:
        print("ERROR: git diff failed", file=sys.stderr); sys.exit(2)
    return [x.strip() for x in r.stdout.splitlines() if x.strip()]

def plan_names(path):
    t = path.read_text(encoding="utf-8")
    ps = re.findall(r"[\w./\\-]+\.(?:java|proto|xml|yml|yaml)", t, re.I)
    return {Path(p.replace("\\","/")).name for p in ps}

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--plan", required=True, type=Path)
    p.add_argument("--base", default="origin/dev-jackfruit")
    a = p.parse_args()
    if not a.plan.is_file():
        print("ERROR: plan missing", file=sys.stderr); return 2
    planned = plan_names(a.plan)
    changed = git_changed(a.base)
    drift = [f for f in changed if Path(f).name not in planned]
    if drift:
        print("DRIFT:", file=sys.stderr)
        for f in drift: print(f"  - {f}", file=sys.stderr)
        return 1
    print(f"OK: {len(changed)} files"); return 0
if __name__ == "__main__": sys.exit(main())
