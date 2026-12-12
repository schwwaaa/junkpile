#!/usr/bin/env python3
"""Compile-check every catalog project in one track (v1, v2 or wgpu).

The catalog audit (audit_examples.py) checks structure; this checks that the
Rust side of each project still compiles. All projects in a run share one
Cargo target directory, so the large shared dependencies (Tauri, wgpu) are
built once and each project after the first takes seconds.

    python3 scripts/check_builds.py --track wgpu
    python3 scripts/check_builds.py --track v2 --only 12-tauri-v2-video-texture-player

Projects that need a platform SDK or a specific OS are listed in
PLATFORM_ONLY and skipped where they can't build; they are reported, not
hidden. Exit status is non-zero if any checked project fails.
"""
from __future__ import annotations

import argparse
import json
import os
import platform
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# path -> (operating systems it can build on, reason)
# (None today: the NDI, Syphon and Spout SDKs are optional Cargo features, so
# every project's default build compiles on any OS.)
PLATFORM_ONLY: dict[str, tuple[set[str], str]] = {}


def projects(track: str) -> list[str]:
    data = json.loads((ROOT / "docs" / "examples.json").read_text())
    return [e["path"] for e in data["examples"] if e["collection"] == track]


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--track", required=True, choices=["v1", "v2", "wgpu"])
    ap.add_argument("--only", action="append", default=[], help="check only projects whose path contains this")
    ap.add_argument("--target-dir", default=str(ROOT / "target-check"))
    args = ap.parse_args()

    env = dict(os.environ, CARGO_TARGET_DIR=args.target_dir)
    here = platform.system()
    results = []
    for path in projects(args.track):
        if args.only and not any(o in path for o in args.only):
            continue
        only = PLATFORM_ONLY.get(path)
        if only and here not in only[0]:
            results.append((path, "SKIP", 0.0, only[1]))
            continue
        crate = ROOT / path / "src-tauri"
        cmd = ["cargo", "check", "--quiet"]
        if (crate / "Cargo.lock").exists():
            cmd.append("--locked")
        start = time.time()
        r = subprocess.run(cmd, cwd=crate, env=env, capture_output=True, text=True)
        took = time.time() - start
        if r.returncode == 0:
            results.append((path, "PASS", took, ""))
        else:
            errors = [l for l in r.stderr.splitlines() if l.startswith("error") or "message:" in l]
            results.append((path, "FAIL", took, " | ".join(errors[:3]) or r.stderr.strip()[-300:]))
        status = results[-1]
        print(f"{status[1]:5} {status[2]:6.0f}s  {path}  {status[3]}", flush=True)

    failed = [r for r in results if r[1] == "FAIL"]
    print(f"\n{args.track}: {sum(r[1] == 'PASS' for r in results)} pass, {len(failed)} fail, "
          f"{sum(r[1] == 'SKIP' for r in results)} skipped (platform-only)")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
