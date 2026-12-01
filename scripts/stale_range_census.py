"""Run the displayed-vs-machine range census over a local checkout of github/advisory-database.

    git clone --depth 1 --filter=blob:none --sparse https://github.com/github/advisory-database.git db
    (cd db && git sparse-checkout set advisories/github-reviewed)
    uv run python scripts/stale_range_census.py db --out out/census

Writes out/census/gaps.json (every disagreement) and summary.json. Registry responses are cached
by ghsi.http, so a re-run is cheap.
"""
from __future__ import annotations

import argparse
import collections
import json
import pathlib
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import asdict

from ghsi.census import ECOSYSTEMS, fetch_versions, gaps_for_advisory, iter_reviewed
from ghsi.http import get_json


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("db", type=pathlib.Path)
    ap.add_argument("--out", type=pathlib.Path, default=pathlib.Path("out/census"))
    ap.add_argument("--ecosystem", nargs="+", default=list(ECOSYSTEMS))
    args = ap.parse_args()

    advs = list(iter_reviewed(args.db))
    with_field = collections.Counter()
    wanted: set[tuple[str, str]] = set()
    for a in advs:
        for e in a.get("affected", []):
            eco = e["package"]["ecosystem"]
            if eco in args.ecosystem and (e.get("database_specific") or {}).get("last_known_affected_version_range"):
                with_field[eco] += 1
                wanted.add((eco, e["package"]["name"]))
    print(f"{len(advs)} reviewed advisories, {sum(with_field.values())} entries with a displayed range, "
          f"{len(wanted)} packages to look up", file=sys.stderr)

    def look(k):
        if k[0] == "crates.io":
            time.sleep(1)  # crates.io crawler policy: 1 request/second
        try:
            return k, fetch_versions(get_json, *k)
        except Exception as e:  # network trouble on one package must not sink the run
            print(f"  ! {k}: {e}", file=sys.stderr)
            return k, None

    versions: dict = {}
    crates = [k for k in wanted if k[0] == "crates.io"]
    rest = [k for k in wanted if k[0] != "crates.io"]
    with ThreadPoolExecutor(max_workers=12) as pool, ThreadPoolExecutor(max_workers=1) as slow:
        futs = [pool.submit(look, k) for k in rest] + [slow.submit(look, k) for k in crates]
        for i, f in enumerate(futs, 1):
            k, v = f.result()
            versions[k] = v
            if i % 500 == 0:
                print(f"  {i}/{len(futs)}", file=sys.stderr)

    gaps = [g for a in advs for g in gaps_for_advisory(a, versions) if g.ecosystem in args.ecosystem]
    found = collections.Counter(k[0] for k, v in versions.items() if v)
    summary = {
        "advisories": len(advs),
        "entries_with_displayed_range": dict(with_field),
        "packages_looked_up": len(wanted),
        "packages_found": dict(found),
        "entries_with_gap": dict(collections.Counter(g.ecosystem for g in gaps)),
        "advisories_with_gap": len({g.ghsa_id for g in gaps}),
        "gap_releases": sum(len(g.gap_versions) for g in gaps),
        "by_severity": dict(collections.Counter(g.severity for g in gaps)),
    }
    args.out.mkdir(parents=True, exist_ok=True)
    (args.out / "gaps.json").write_text(json.dumps([asdict(g) for g in gaps], indent=1))
    (args.out / "summary.json").write_text(json.dumps(summary, indent=2))
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
