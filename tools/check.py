#!/usr/bin/env python3
"""Validate problems, results and judges. Used by CI on every pull request.

  python3 tools/check.py
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402

try:
    fields = {f["id"]: f for f in build.load_yaml(build.ROOT / "fields.yml")}
    problems = build.load_problems(fields)
    ids = {p["id"] for p in problems}
    results = build.load_results(ids)
    judges = build.load_judges(ids)
    for pid, j in judges.items():
        if j.get("status") not in ("draft", "ready"):
            raise build.DataError(f"judges/{pid}/judge.yml: status must be draft or ready")
        if not j.get("built_by"):
            raise build.DataError(f"judges/{pid}/judge.yml: built_by must list at least one handle")
    for r in results:
        for rep in r["reproductions"]:
            if rep.get("by") == r["handle"]:
                raise build.DataError(f"{r['path']}: a reproduction must be by someone other than the author")
except build.DataError as e:
    print(f"error: {e}", file=sys.stderr)
    sys.exit(1)
print(f"ok: {len(problems)} problems, {len(results)} results, {len(judges)} judges")
