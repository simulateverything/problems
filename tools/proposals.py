#!/usr/bin/env python3
"""Automated review of proposed problems, and turning approved ones into pull requests.

  python3 tools/proposals.py check <issue-number> [--comment]   # run the checks, optionally post them
  python3 tools/proposals.py check-file proposal.md             # check a draft before sending it
  python3 tools/proposals.py to-pr <issue-number>               # after a maintainer adds the "approved" label

The checks are deliberately mechanical: they catch missing sections, targets that can't be
measured, speed targets with no hardware, no held-out data, likely duplicates. Whether a
problem is worth doing is a judgement for maintainers and people from the field.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402
import svlib  # noqa: E402

ROOT = build.ROOT
MARK = "<!-- simulateverything:proposal-check -->"
ICON = {"pass": "✅", "warn": "⚠️", "fail": "❌"}


def gh(*args, input_text=None):
    r = subprocess.run(["gh", *args], capture_output=True, text=True, input=input_text)
    if r.returncode:
        raise RuntimeError(f"gh {' '.join(args)}: {r.stderr.strip()}")
    return r.stdout


def context():
    cfg = yaml.safe_load((ROOT / "site.yml").read_text())
    repo = os.environ.get("GITHUB_REPOSITORY") or cfg["repo"]
    fields = {f["id"]: f for f in build.load_yaml(ROOT / "fields.yml")}
    problems = build.load_problems(fields)
    return repo, fields, problems


def render(checks, summary, title) -> str:
    head = ("✅ **Ready for review.** The automated checks found nothing blocking." if summary["ok"]
            else f"❌ **{summary['fail']} thing(s) to fix** before review. Edit the issue and the checks run again.")
    rows = "\n".join(f"| {ICON[c['level']]} | {c['label']} | {c['detail']} |" for c in checks)
    return (f"{MARK}\n### Automated check: {title}\n\n{head}\n\n| | Check | Notes |\n|---|---|---|\n{rows}\n\n"
            "Next: a maintainer and someone from the field read it. If it’s accepted, they add the "
            "`approved` label and a pull request with the new problem page is opened automatically.\n\n"
            "<sub>These checks are mechanical (structure, measurability, duplicates). They don’t judge whether "
            "the problem is worth doing; people do.</sub>")


def cmd_check(args):
    repo, fields, problems = context()
    issue = json.loads(gh("api", f"repos/{repo}/issues/{args.issue}"))
    others = [{"title": re.sub(r"^\s*proposal\s*:\s*", "", i["title"], flags=re.I), "summary": ""}
              for i in json.loads(gh("api", f"repos/{repo}/issues?state=open&per_page=100"))
              if i["number"] != args.issue and re.match(r"^\s*proposal\s*:", i["title"], re.I) and "pull_request" not in i]
    p = svlib.proposal_from_issue(issue.get("body") or "")
    if not p["title"]:
        p["title"] = re.sub(r"^\s*proposal\s*:\s*", "", issue["title"], flags=re.I)
    checks = svlib.check_proposal(p, fields, problems, others)
    summary = svlib.summarize_checks(checks)
    body = render(checks, summary, p["title"])
    print(body)
    if not args.comment:
        return
    for name, color in {"proposal": "1452b8", "checks-passed": "1a7f37", "needs-changes": "d1242f", "approved": "0e8a16"}.items():
        subprocess.run(["gh", "label", "create", name, "-R", repo, "--color", color], capture_output=True)
    add, remove = ("checks-passed", "needs-changes") if summary["ok"] else ("needs-changes", "checks-passed")
    gh("issue", "edit", str(args.issue), "-R", repo, "--add-label", f"proposal,{add}")
    subprocess.run(["gh", "issue", "edit", str(args.issue), "-R", repo, "--remove-label", remove], capture_output=True)
    comments = json.loads(gh("api", f"repos/{repo}/issues/{args.issue}/comments?per_page=100"))
    mine = [c for c in comments if MARK in (c.get("body") or "")]
    if mine:
        gh("api", "-X", "PATCH", f"repos/{repo}/issues/comments/{mine[0]['id']}", "-F", "body=@-", input_text=body)
    else:
        gh("api", "-X", "POST", f"repos/{repo}/issues/{args.issue}/comments", "-F", "body=@-", input_text=body)


def cmd_check_file(args):
    _, fields, problems = context()
    p = svlib.proposal_from_issue(Path(args.path).read_text())
    checks = svlib.check_proposal(p, fields, problems)
    print(render(checks, svlib.summarize_checks(checks), p["title"] or args.path))
    sys.exit(0 if svlib.summarize_checks(checks)["ok"] else 1)


def cmd_to_pr(args):
    repo, fields, problems = context()
    issue = json.loads(gh("api", f"repos/{repo}/issues/{args.issue}"))
    if "approved" not in {lb["name"] for lb in issue["labels"]}:
        raise RuntimeError("the issue doesn't have the 'approved' label")
    p = svlib.proposal_from_issue(issue.get("body") or "")
    if not p["title"]:
        p["title"] = re.sub(r"^\s*proposal\s*:\s*", "", issue["title"], flags=re.I)
    checks = svlib.check_proposal(p, fields, problems)
    if not svlib.summarize_checks(checks)["ok"]:
        raise RuntimeError("the proposal still fails automated checks; fix those first")
    taken = {q["id"] for q in problems}
    base = svlib.slugify(p["title"])
    pid, n = base, 2
    while pid in taken:
        pid, n = f"{base}-{n}", n + 1
    pid, text = svlib.proposal_to_markdown(p, fields, issue["user"]["login"], args.issue, pid)
    path = ROOT / "problems" / f"{pid}.md"
    path.write_text(text, encoding="utf-8")
    build.load_problems(fields)  # raises if the generated file is invalid
    branch = f"proposal-{args.issue}"
    for c in (["git", "checkout", "-b", branch], ["git", "add", str(path)],
              ["git", "commit", "-m", f"problem: {pid}\n\nFrom proposal #{args.issue} by @{issue['user']['login']}."],
              ["git", "push", "-u", "origin", branch]):
        subprocess.run(c, check=True, cwd=ROOT)
    url = gh("pr", "create", "-R", repo, "--head", branch, "--title", f"problem: {pid}", "--body",
             f"Generated from proposal #{args.issue} by @{issue['user']['login']}, after it was approved.\n\n"
             f"Please check the front matter (field, difficulty, tags, target wording) before merging.\n\nCloses #{args.issue}").strip()
    gh("issue", "comment", str(args.issue), "-R", repo, "--body", f"Approved. The new problem page is in {url}.")
    print(url)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    c = sub.add_parser("check")
    c.add_argument("issue", type=int)
    c.add_argument("--comment", action="store_true")
    f = sub.add_parser("check-file")
    f.add_argument("path")
    t = sub.add_parser("to-pr")
    t.add_argument("issue", type=int)
    args = ap.parse_args()
    {"check": cmd_check, "check-file": cmd_check_file, "to-pr": cmd_to_pr}[args.cmd](args)


if __name__ == "__main__":
    try:
        main()
    except (RuntimeError, build.DataError) as e:
        print(f"proposals: {e}", file=sys.stderr)
        sys.exit(1)
