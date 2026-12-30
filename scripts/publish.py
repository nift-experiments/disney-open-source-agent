#!/usr/bin/env python3
"""Complete dependency-aware Disney OSPO agent publication.

Runs only changed preparation and then Nift's incremental build. Use --all for
an explicitly clean rebuild (cold source-to-site).
"""
from __future__ import annotations
import argparse, json, subprocess, sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from prepare import prepare

ROOT = Path(__file__).resolve().parents[1]
NIFT = '/root/bin/nift' if Path('/root/bin/nift').exists() else '/home/nick/.local/bin/nift'

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--all', action='store_true'); ap.add_argument('--nift', default=NIFT)
    ap.add_argument('--data'); a = ap.parse_args()
    t0 = time.perf_counter()
    prep = prepare(ROOT, a.data, quiet=True)
    cmd = [a.nift, 'build'] + (['--all'] if a.all else [])
    p = subprocess.run(cmd, cwd=ROOT, text=True, capture_output=True)
    if p.returncode != 0:
        sys.stderr.write(p.stdout + p.stderr); raise SystemExit(p.returncode)
    import re
    m = re.search(r'📦 (\d+) files? (?:re)?built', p.stdout)
    rebuilt = int(m.group(1)) if m else 0
    print(json.dumps({'ok': True, 'prep_seconds': prep['seconds'], 'prep_changed': prep['changed'], 'nift_output': p.stdout.strip().splitlines()[-2:] if p.stdout.strip() else [], 'rebuilt': rebuilt, 'seconds': round(time.perf_counter()-t0,4)}))
if __name__ == '__main__': main()
