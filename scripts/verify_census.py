"""Second pass over out/census/gaps.json: does git agree that the gap releases lack the fix?

For each disagreement, take the fix commits linked from the advisory and ask GitHub whether they are
in the tag of the patched release and of the gap releases closest to it (at most --per-entry).

  stale_display   patched release has a fix commit, no checked gap release has one -> the displayed
                  range is wrong; those releases are vulnerable but shown as unaffected
  machine_too_wide  a gap release already contains a fix commit -> the machine range is the wrong one
  unverified      no fix commit linked, or no matching tags

Ancestry is a lead, not proof: a human still reads the code at the tag (or the published artifact)
before anything is submitted.
"""
from __future__ import annotations

import argparse
import collections
import json
import pathlib
import sys

from ghsi import sources
from ghsi.census import iter_reviewed
from ghsi.fixcheck import COMMIT_URL, github_compare
from ghsi.gaps import _contains_fix
from ghsi.http import RateLimitLow, get_json


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("db", type=pathlib.Path)
    ap.add_argument("--census", type=pathlib.Path, default=pathlib.Path("out/census"))
    ap.add_argument("--per-entry", type=int, default=3)
    args = ap.parse_args()

    gaps = json.loads((args.census / "gaps.json").read_text())
    wanted = {g["ghsa_id"] for g in gaps}
    advs = {a["id"]: a for a in iter_reviewed(args.db) if a["id"] in wanted}
    compare = github_compare(get_json, sources._gh_headers())
    done = 0
    try:
        for g in gaps:
            adv = advs[g["ghsa_id"]]
            commits = []
            for ref in adv.get("references", []):
                m = COMMIT_URL.match(ref.get("url", ""))
                if m:
                    commits.append(m.groups())
            g["fix_commits"] = len(commits)
            fixed = [f for f in g["fixed"]]
            if not commits or not fixed:
                g["verdict"] = "unverified"
                continue
            # the patched release on the same line as the gap: the smallest fixed version above the gap
            patched = {f: _contains_fix(compare, commits, g["package"], f) for f in fixed}
            checked = {v: _contains_fix(compare, commits, g["package"], v) for v in g["gap_versions"][-args.per_entry:]}
            g["patched_contains_fix"], g["gap_contains_fix"] = patched, checked
            known = {v: r for v, r in checked.items() if r is not None}
            if any(known.values()):
                g["verdict"] = "machine_too_wide"
            elif known and any(patched.values()):
                g["verdict"] = "stale_display"
            else:
                g["verdict"] = "unverified"
            done += 1
    except RateLimitLow as e:
        print(f"stopped early after {done}: {e}", file=sys.stderr)
    (args.census / "verified.json").write_text(json.dumps(gaps, indent=1))
    c = collections.Counter(g.get("verdict", "not_reached") for g in gaps)
    sev = collections.Counter((g.get("verdict"), g["severity"]) for g in gaps if g.get("verdict") == "stale_display")
    print(json.dumps({"verdicts": dict(c), "stale_by_severity": {k[1]: v for k, v in sev.items()}}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
