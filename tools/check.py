#!/usr/bin/env python3
"""Validate problems, benchmarks and results. Runs on every pull request.

  python3 tools/check.py           # errors fail; quality notes are printed as warnings
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402
import svlib  # noqa: E402

try:
    fields = {f["id"]: f for f in build.load_yaml(build.ROOT / "fields.yml")}
    problems = build.load_problems(fields)
    ids = {p["id"] for p in problems}
    results = build.load_results(ids)
    benchmarks = build.load_benchmarks(ids)
    for r in results:
        for rep in r["reproductions"]:
            if rep.get("by") == r["handle"]:
                raise build.DataError(f"{r['path']}: a reproduction must be by someone other than the author")
        b = benchmarks.get(r["problem"])
        if r["status"] in build.COUNTED and not (b and b["status"] == "ready"):
            raise build.DataError(f"{r['path']}: can't be {r['status']} before the problem's benchmark is ready")
        if r["status"] in build.COUNTED and len({x.get('by') for x in r["reproductions"]}) < 2:
            raise build.DataError(f"{r['path']}: {r['status']} needs at least two independent reproductions")
except build.DataError as e:
    print(f"error: {e}", file=sys.stderr)
    sys.exit(1)

warnings = 0
# Duplicate detection compares each problem with the others; an index of words keeps that fast
# when there are thousands.
toks = {p["id"]: svlib._tokens(p["title"] + " " + p["short"] + " " + " ".join(p["tags"])) for p in problems}
index = {}
for p in problems:
    for w in toks[p["id"]]:
        index.setdefault(w, []).append(p)
for p in problems:
    body = p["body"]
    sec = lambda h: (body.split(f"## {h}", 1)[1].split("\n## ", 1)[0] if f"## {h}" in body else "")  # noqa: E731
    prop = {"title": p["title"], "field": p["field"], "summary": p["short"], "short": sec("The short version"),
            "why": sec("Why it matters"), "target": "\n".join(f"{t['metric']} | {t['goal']}" for t in p["target"]),
            "benchmark": sec("The benchmark"), "existing": sec("What exists today"), "start": sec("Where to start"),
            "references": " ".join(x["url"] for x in p["starting_points"]), "difficulty": str(p["difficulty"])}
    mine = svlib._tokens(p["title"] + " " + p["short"])
    others = list({q["id"]: q for w in mine for q in index.get(w, []) if q["id"] != p["id"]}.values())
    for c in svlib.check_proposal(prop, fields, others):
        if c["level"] == "fail":
            print(f"error: {p['path']}: {c['label']}: {c['detail']}", file=sys.stderr)
            sys.exit(1)
        if c["level"] == "warn":
            warnings += 1
            print(f"note: {p['path']}: {c['label']}: {c['detail']}")
print(f"ok: {len(problems)} problems, {len(benchmarks)} benchmarks, {len(results)} results"
      + (f", {warnings} notes" if warnings else ""))
