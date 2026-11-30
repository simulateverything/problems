#!/usr/bin/env python3
"""Tally verification reports on a result pull request, and label it.

Runs in GitHub Actions whenever a result PR changes or gets a comment. It reads the result
file from the PR (as data; no PR code is ever run) and every comment containing a report
from tools/verify.py, then:

  - ignores reports from the PR's author, reports made without the sandbox or with --local,
    and reports about a different commit, container image or benchmark version
  - keeps each person's latest report
  - labels the PR: "needs-verification", "reproduced" (enough independent matching reports
    and none disagreeing) or "disputed" (someone could not reproduce it)
  - keeps one summary comment up to date, including the YAML a maintainer pastes in on merge

  python3 tools/tally.py <pr-number> [--dry-run]
"""
from __future__ import annotations

import argparse
import base64
import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "tools"))
import svlib  # noqa: E402

MARK = "<!-- simulateverything:tally -->"
LABELS = {"needs-verification": "fbca04", "reproduced": "1a7f37", "disputed": "d1242f"}


def gh(*args, input_text=None):
    r = subprocess.run(["gh", *args], capture_output=True, text=True, input=input_text)
    if r.returncode:
        raise RuntimeError(f"gh {' '.join(args)}: {r.stderr.strip()}")
    return r.stdout


def gh_json(path):
    return json.loads(gh("api", path))


def gh_paged(path):
    out, page = [], 1
    while True:
        batch = gh_json(f"{path}{'&' if '?' in path else '?'}per_page=100&page={page}")
        out += batch
        if len(batch) < 100:
            return out
        page += 1


def canonical(obj) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def extract_report(body: str):
    m = re.search(r"```json\s*(\{.*?\"simulateverything_report\".*?\})\s*```", body or "", re.S)
    if not m:
        return None
    try:
        return json.loads(m.group(1))
    except ValueError:
        return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pr", type=int)
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()
    cfg = yaml.safe_load((ROOT / "site.yml").read_text())
    repo = os.environ.get("GITHUB_REPOSITORY") or cfg["repo"]
    need = int(cfg.get("verifications_required", 2))

    pr = gh_json(f"repos/{repo}/pulls/{args.pr}")
    if not re.match(r"^\s*result\s*:", pr["title"], re.I):
        print("not a result pull request; nothing to do")
        return
    author = pr["user"]["login"]
    files = gh_paged(f"repos/{repo}/pulls/{args.pr}/files")
    res = [f for f in files if re.fullmatch(r"results/[a-z0-9-]+/[^/]+\.yaml", f["filename"]) and f["status"] != "removed"]
    if len(res) != 1:
        summary = f"{MARK}\n### Verification tally\n\nThis pull request must add exactly one `results/<id>/<file>.yaml`."
        state, rows, result = "needs-verification", [], None
    else:
        head = pr["head"]
        c = gh_json(f"repos/{head['repo']['full_name']}/contents/{res[0]['filename']}?ref={head['sha']}")
        result = yaml.safe_load(base64.b64decode(c["content"]).decode())
        image = result.get("image") or (result.get("check") or {}).get("image")
        if not image:
            spec_path = ROOT / "benchmarks" / str(result.get("problem")) / "benchmark.yml"
            image = (yaml.safe_load(spec_path.read_text()) or {}).get("image") if spec_path.exists() else None

        latest = {}
        for cm in gh_paged(f"repos/{repo}/issues/{args.pr}/comments"):
            rep = extract_report(cm.get("body"))
            if rep is None:
                continue
            who = cm["user"]["login"]
            why = None
            claimed_hash = rep.get("report_sha256")
            if who == author:
                why = "posted by the author"
            elif rep.get("mode") != "sandbox" or rep.get("self_run"):
                why = "not a sandboxed, independent run"
            elif rep.get("commit") != result.get("commit"):
                why = "different commit"
            elif image and rep.get("image") != image:
                why = "different container image"
            elif str(rep.get("benchmark_version")) != svlib.check_version(result):
                why = "different check recipe"
            elif rep.get("problem") != result.get("problem"):
                why = "different problem"
            else:
                body = {k: v for k, v in rep.items() if k != "report_sha256"}
                if hashlib.sha256(canonical(body).encode()).hexdigest() != claimed_hash:
                    why = "report was edited after it was made"
            latest[who] = {"who": who, "verdict": rep.get("verdict"), "why": why, "url": cm["html_url"],
                           "gpus": (", ".join(g.get("name", "") for g in (rep.get("hardware") or {}).get("gpus", []))
                                    or (rep.get("hardware") or {}).get("cpu") or "CPU")
                                   + f" · {(rep.get('allocation') or {}).get('cpus', '?')} cores",
                           "date": (rep.get("created") or cm["created_at"])[:10],
                           "meets": rep.get("meets_target"), "metrics": rep.get("metrics") or {}}
        rows = list(latest.values())
        valid = [r for r in rows if not r["why"]]
        ok = [r for r in valid if r["verdict"] == "reproduced"]
        bad = [r for r in valid if r["verdict"] == "not-reproduced"]
        if bad:
            state = "disputed"
        elif len(ok) >= need:
            state = "reproduced"
        else:
            state = "needs-verification"

        table = "\n".join(
            f"| @{r['who']} | {r['gpus']} | {r['verdict']} | {'counted' if not r['why'] else 'not counted: ' + r['why']} | [report]({r['url']}) |"
            for r in rows) or "| – | – | – | – | – |"
        headline = {
            "reproduced": f"✅ **Reproduced** by {len(ok)} independent verifiers. Ready for a maintainer’s review.",
            "disputed": f"❌ **Disputed**: {len(bad)} verifier(s) could not reproduce it. The author and verifiers should compare notes.",
            "needs-verification": f"⏳ **{len(ok)} of {need}** independent matching reports so far. "
                                  f"Anyone with suitable hardware can help: `python3 tools/verify.py run {args.pr} --post`",
        }[state]
        summary = (f"{MARK}\n### Verification tally\n\n{headline}\n\n"
                   f"| Verifier | Hardware | Verdict | Status | |\n|---|---|---|---|---|\n{table}\n")
        if state == "reproduced":
            snippet = yaml.safe_dump({"status": "reproduced", "reproductions": [
                {"by": r["who"], "hardware": r["gpus"], "date": r["date"], "report": r["url"]} for r in ok]},
                sort_keys=False, allow_unicode=True)
            summary += f"\n**For the maintainer who merges:** set these fields in the result file.\n\n```yaml\n{snippet}```\n"
        summary += "\n<sub>Updated automatically by tools/tally.py. A maintainer reviews every result before it is merged.</sub>"

    print(summary)
    if args.dry_run:
        return
    for name, color in LABELS.items():
        subprocess.run(["gh", "label", "create", name, "-R", repo, "--color", color, "--force"], capture_output=True)
    current = {lb["name"] for lb in pr.get("labels", [])}
    for name in LABELS:
        if name == state and name not in current:
            gh("pr", "edit", str(args.pr), "-R", repo, "--add-label", name)
        elif name != state and name in current:
            gh("pr", "edit", str(args.pr), "-R", repo, "--remove-label", name)
    existing = [cm for cm in gh_paged(f"repos/{repo}/issues/{args.pr}/comments") if MARK in (cm.get("body") or "")]
    if existing:
        gh("api", "-X", "PATCH", f"repos/{repo}/issues/comments/{existing[0]['id']}", "-F", "body=@-", input_text=summary)
    else:
        gh("api", "-X", "POST", f"repos/{repo}/issues/{args.pr}/comments", "-F", "body=@-", input_text=summary)


if __name__ == "__main__":
    try:
        main()
    except RuntimeError as e:
        print(f"tally: {e}", file=sys.stderr)
        sys.exit(1)
