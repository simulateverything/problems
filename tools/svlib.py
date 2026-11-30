"""Shared helpers for Simulate Everything tools (no third-party imports beyond PyYAML).

- parse_issue_form():   read the body GitHub writes for issue forms
- check_proposal():     the automated review a proposed problem gets
- proposal_to_markdown(): turn an approved proposal into problems/<id>.md
- validate_benchmark(): the rules a benchmark spec must follow before it can be "ready"
- compare(), gpu_class(): used by the verifier and the site
"""
from __future__ import annotations

import datetime as dt
import re

# --------------------------------------------------------------------------- issue forms
NO_RESPONSE = {"", "_no response_", "none", "n/a"}


def parse_issue_form(body: str) -> dict:
    """GitHub issue forms render as '### Label\\n\\nvalue' blocks. Returns {label_lower: value}."""
    out, cur, buf = {}, None, []
    for line in (body or "").splitlines():
        m = re.match(r"^###\s+(.+?)\s*$", line)
        if m:
            if cur is not None:
                out[cur] = "\n".join(buf).strip()
            cur, buf = m.group(1).strip().lower(), []
        elif cur is not None:
            buf.append(line)
    if cur is not None:
        out[cur] = "\n".join(buf).strip()
    return {k: ("" if v.strip().lower() in NO_RESPONSE else v) for k, v in out.items()}


def slugify(text: str, max_words: int = 6) -> str:
    words = re.findall(r"[a-z0-9]+", text.lower())
    stop = {"a", "an", "the", "of", "for", "to", "in", "on", "at", "and", "with", "by"}
    words = [w for w in words if w not in stop][:max_words]
    return "-".join(words) or "problem"


# --------------------------------------------------------------------------- comparisons
OPS = {
    "<=": lambda a, b: a <= b, "<": lambda a, b: a < b,
    ">=": lambda a, b: a >= b, ">": lambda a, b: a > b,
    "==": lambda a, b: a == b,
}


def compare(op: str, measured: float, value: float) -> bool:
    return OPS[op](measured, value)


GPU_CLASSES = ["B200", "B100", "GB200", "H200", "H100", "GH200", "A100", "A10G", "A10", "L40S", "L40", "L4",
               "V100", "T4", "RTX 5090", "RTX 4090", "RTX 4080", "RTX 3090", "RTX 3080", "RTX A6000",
               "RTX 6000", "MI300X", "MI300A", "MI250X", "MI250", "MI210", "Apple M"]


def gpu_class(name: str) -> str:
    n = re.sub(r"\s+", " ", (name or "").upper().replace("GEFORCE", "").replace("NVIDIA", "").replace("AMD", "")).strip()
    for c in GPU_CLASSES:
        if c.upper() in n:
            return c
    return (name or "Other").strip()[:40] or "Other"


# --------------------------------------------------------------------------- benchmark specs
SHA256 = re.compile(r"^[0-9a-f]{64}$")
PINNED_IMAGE = re.compile(r"^[\w.\-/:]+@sha256:[0-9a-f]{64}$")


def validate_benchmark(spec: dict, where: str) -> list[str]:
    """Return a list of problems. A 'ready' benchmark must have none."""
    errs = []
    status = spec.get("status")
    if status not in ("draft", "ready"):
        errs.append(f"{where}: status must be draft or ready")
    if not spec.get("built_by"):
        errs.append(f"{where}: built_by must list at least one GitHub handle")
    if status != "ready":
        return errs
    if not spec.get("version"):
        errs.append(f"{where}: version is required")
    if not PINNED_IMAGE.match(str(spec.get("image", ""))):
        errs.append(f"{where}: image must be pinned by digest, e.g. ghcr.io/org/img@sha256:<64 hex>")
    cmd = spec.get("command")
    if not (isinstance(cmd, list) and cmd and all(isinstance(c, str) for c in cmd)):
        errs.append(f"{where}: command must be a list of strings (no shell)")
    for i, d in enumerate(spec.get("data") or []):
        if not (isinstance(d, dict) and d.get("name") and d.get("url") and SHA256.match(str(d.get("sha256", "")))):
            errs.append(f"{where}: data[{i}] needs name, url and a 64-hex sha256")
    hw = spec.get("hardware") or {}
    if not isinstance(hw, dict) or not hw.get("class"):
        errs.append(f"{where}: hardware.class is required (e.g. H100, or CPU)")
    lim = spec.get("limits") or {}
    if not isinstance(lim.get("timeout_minutes"), (int, float)) or lim["timeout_minutes"] <= 0:
        errs.append(f"{where}: limits.timeout_minutes must be a positive number")
    checks = spec.get("checks")
    if not (isinstance(checks, list) and checks):
        errs.append(f"{where}: checks must be a non-empty list")
        return errs
    ids = set()
    for i, c in enumerate(checks):
        w = f"{where}: checks[{i}]"
        if not isinstance(c, dict):
            errs.append(f"{w} must be a mapping")
            continue
        for k in ("id", "target", "metric", "op", "value"):
            if k not in c:
                errs.append(f"{w} is missing '{k}'")
        if c.get("op") not in OPS:
            errs.append(f"{w}: op must be one of {', '.join(OPS)}")
        if not isinstance(c.get("value"), (int, float)):
            errs.append(f"{w}: value must be a number")
        if c.get("id") in ids:
            errs.append(f"{w}: duplicate id {c.get('id')}")
        ids.add(c.get("id"))
        for k in ("rel_tol", "abs_tol"):
            if k in c and not (isinstance(c[k], (int, float)) and c[k] >= 0):
                errs.append(f"{w}: {k} must be a non-negative number")
        if "rel_tol" not in c and "abs_tol" not in c:
            errs.append(f"{w}: give rel_tol or abs_tol, how close an independent re-run must be")
    return errs


def check_version(result: dict) -> str:
    """Which recipe a result is re-run with. A result can carry its own `check:` block (the usual case),
    or point at a shared check kit in benchmarks/<id>/ by `benchmark_version`."""
    import hashlib
    import json
    if isinstance(result.get("check"), dict):
        body = json.dumps(result["check"], sort_keys=True, separators=(",", ":"), ensure_ascii=False)
        return "inline-" + hashlib.sha256(body.encode()).hexdigest()[:12]
    return str(result.get("benchmark_version", ""))


# --------------------------------------------------------------------------- proposals
PROPOSAL_FIELDS = {
    "title": "the tool, in a few words",
    "field": "field",
    "summary": "one-sentence summary",
    "short": "the short version",
    "why": "why it matters",
    "target": "target",
    "benchmark": "how to check it",
    "existing": "what exists today",
    "start": "where to start",
    "references": "references",
    "difficulty": "difficulty (1–100, your estimate)",
    "compute": "compute to expect",
}
REQUIRED = ["title", "field", "summary", "short", "target", "benchmark"]

COMPARATOR = re.compile(r"[≤≥<>=±×]|\b(within|at most|at least|no more than|no less than|lower than|higher than|"
                        r"less than|more than|below|above|under|over|faster than|better than|fewer than)\b", re.I)
NUMBER = re.compile(r"\d")
PASSFAIL = re.compile(r"\b(no|none|zero|every|all|only|pass|passes|without|approved|builds|same|agree|agrees)\b", re.I)
COSTY = re.compile(r"\d\s*(s|sec|seconds?|min|minutes?|h|hours?|days?)\b|\b(speed|throughput|wall[- ]?time|cost|"
                   r"gpu-hours?|cpu-hours?|per second|faster|steps? per|ns/day|latency)\b", re.I)
HARDWARE = re.compile(r"\b(gpu|cpu|node|core|cores|h100|h200|a100|b200|mi300|hardware|machine|rtx|laptop)\b", re.I)
HELDOUT = re.compile(r"held[- ]out|holds? out|holding out|blind|hidden|unseen|never[- ]published|fresh|test set|after .{0,40}frozen", re.I)
REFERENCE = re.compile(r"reference|experiment|database|measured|exact|ccsd|benchmark set|literature|published", re.I)
STOP = set("a an the of for to in on at and with by is are be it its that this from as or into than at".split())


def parse_targets(text: str) -> list[dict]:
    rows = []
    for line in (text or "").splitlines():
        line = re.sub(r"^\s*[-*•]\s*", "", line).strip()
        if not line:
            continue
        if "|" in line:
            metric, goal = [x.strip() for x in line.split("|", 1)]
        elif ":" in line:
            metric, goal = [x.strip() for x in line.split(":", 1)]
        else:
            metric, goal = line, ""
        rows.append({"metric": metric, "goal": goal})
    return rows


def _tokens(text: str) -> set:
    return {w for w in re.findall(r"[a-z0-9()]+", (text or "").lower()) if len(w) > 2 and w not in STOP}


def check_proposal(p: dict, fields: dict, problems: list[dict], others: list[dict] = ()) -> list[dict]:
    """p uses the keys of PROPOSAL_FIELDS. Returns [{level: pass|warn|fail, label, detail}]."""
    out = []

    def add(level, label, detail=""):
        out.append({"level": level, "label": label, "detail": detail})

    missing = [PROPOSAL_FIELDS[k] for k in REQUIRED if not (p.get(k) or "").strip()]
    if missing:
        add("fail", "Required sections", "Missing: " + ", ".join(missing))
    else:
        add("pass", "Required sections", "All present")

    f = (p.get("field") or "").strip().lower()
    names = {v["name"].lower(): k for k, v in fields.items()} | {k: k for k in fields}
    if f in names:
        add("pass", "Field", fields[names[f]]["name"])
    elif f:
        add("warn", "Field", f"“{p.get('field')}” isn’t one of the current fields. A maintainer decides whether to add it.")

    s = (p.get("summary") or "").strip()
    if s:
        if len(s) > 220 or len(re.findall(r"[.!?](\s|$)", s)) > 1:
            add("warn", "Summary", "Aim for one sentence under 220 characters.")
        else:
            add("pass", "Summary", "One sentence")

    sv = p.get("short") or ""
    n_words = len(sv.split())
    if sv:
        sentences = [x for x in re.split(r"[.!?]+\s", sv) if x.strip()]
        avg = n_words / max(1, len(sentences))
        if n_words < 60:
            add("warn", "Short version", f"{n_words} words. Give a curious non-specialist a bit more: what it is, why it’s hard, what’s asked.")
        elif n_words > 700:
            add("warn", "Short version", f"{n_words} words. Shorter is better here; move detail to other sections.")
        elif avg > 32:
            add("warn", "Short version", f"Sentences average {avg:.0f} words. Shorter sentences read better.")
        else:
            add("pass", "Short version", f"{n_words} words")

    rows = parse_targets(p.get("target", ""))
    if rows:
        numeric = [r for r in rows if NUMBER.search(r["goal"] or r["metric"]) and COMPARATOR.search(r["goal"] or r["metric"])]
        loose = [r for r in rows if r not in numeric and not PASSFAIL.search(r["goal"] + " " + r["metric"])
                 and not COMPARATOR.search(r["goal"] or r["metric"])]
        cost = [r for r in rows if COSTY.search(r["metric"] + " " + r["goal"])]
        quality = [r for r in rows if r not in cost]
        if not numeric:
            add("fail", "Measurable target", "No line has a comparator and a number (e.g. “MAE ≤ 0.5 kcal/mol”).")
        else:
            add("pass", "Measurable target", f"{len(numeric)} of {len(rows)} lines are numeric")
        if loose:
            add("warn", "Vague target lines", "; ".join(f"“{r['metric']} {r['goal']}”".strip() for r in loose[:3])
                + ". Make each one a number or a pass/fail test.")
        if not quality:
            add("fail", "Accuracy target", "Every line is about speed or cost. Add at least one accuracy or quality line, "
                "so a fast-but-wrong result can’t meet the target.")
        no_hw = [r for r in cost if not HARDWARE.search(r["metric"] + " " + r["goal"])]
        if no_hw:
            add("warn", "Hardware for cost targets", "Say what hardware these are measured on: "
                + "; ".join(f"“{r['metric']}”" for r in no_hw[:3]))
        elif cost:
            add("pass", "Hardware for cost targets", "Stated")

    b = p.get("benchmark") or ""
    if b:
        if HELDOUT.search(b):
            add("pass", "Held-out data", "The checking plan keeps data back")
        else:
            add("warn", "Held-out data", "Say how test data is kept back (a hidden set, or data generated after code is frozen), "
                "unless results are checked against a reference code on fresh inputs, where it matters less.")
        if REFERENCE.search(b):
            add("pass", "Reference data", "Named")
        else:
            add("warn", "Reference data", "Say where the reference numbers come from.")

    refs = re.findall(r"https?://\S+", (p.get("references") or "") + " " + (p.get("existing") or "") + " " + (p.get("start") or ""))
    add("pass" if refs else "warn", "References", f"{len(refs)} link(s)" if refs else "Add at least one paper or code link.")

    d = (p.get("difficulty") or "").strip()
    if d:
        m = re.match(r"^\d+", d)
        if not m or not 1 <= int(m.group(0)) <= 100:
            add("warn", "Difficulty", "Use a whole number from 1 to 100.")

    mine = _tokens((p.get("title") or "") + " " + (p.get("summary") or ""))
    best = None
    for q in list(problems) + list(others):
        theirs = _tokens(q.get("title", "") + " " + q.get("short", q.get("summary", "")) + " " + " ".join(q.get("tags", [])))
        if mine and theirs:
            j = len(mine & theirs) / len(mine | theirs)
            if j >= 0.3 and (best is None or j > best[0]):
                best = (j, q)
    if best:
        add("warn", "Possible duplicate", f"Looks similar to “{best[1].get('title')}”. Say how this one differs.")
    else:
        add("pass", "Duplicates", "Nothing similar found")
    return out


def summarize_checks(checks: list[dict]) -> dict:
    n = {"pass": 0, "warn": 0, "fail": 0}
    for c in checks:
        n[c["level"]] += 1
    n["ok"] = n["fail"] == 0
    return n


def proposal_from_issue(body: str) -> dict:
    form = parse_issue_form(body)
    out = {k: form.get(label, "") for k, label in PROPOSAL_FIELDS.items()}
    out["benchmark"] = out["benchmark"] or form.get("the benchmark", "")  # older form label
    return out


def proposal_to_markdown(p: dict, fields: dict, author: str, issue: int, pid: str | None = None) -> tuple[str, str]:
    import yaml
    pid = pid or slugify(p["title"])
    f = (p.get("field") or "").strip().lower()
    names = {v["name"].lower(): k for k, v in fields.items()} | {k: k for k in fields}
    m = re.match(r"^\d+", (p.get("difficulty") or "").strip())
    refs = re.findall(r"https?://[^\s)>\]]+", p.get("references") or "")
    meta = {
        "id": pid,
        "title": p["title"].strip(),
        "short": p["summary"].strip(),
        "field": names.get(f, "chemistry"),
        "tags": [],
        "difficulty": max(1, min(100, int(m.group(0)))) if m else 60,
        "status": "open",
        "unlocks": (p.get("why") or "").strip().split("\n")[0][:300],
        "target": parse_targets(p["target"]),
        "compute": (p.get("compute") or "").strip(),
        "starting_points": [{"name": re.sub(r"^https?://(www\.)?", "", u).split("/")[0], "url": u, "note": ""} for u in refs[:6]],
        "proposed_by": author,
        "proposal": issue,
        "added": dt.date.today().isoformat(),
    }
    sections = [("The short version", p.get("short")), ("Why it matters", p.get("why")),
                ("How it gets checked", p.get("benchmark")),
                ("What exists today", p.get("existing")), ("Where to start", p.get("start")),
                ("What counts", "A reproduced result that meets every line of the target table.")]
    body = "\n\n".join(f"## {h}\n\n{(t or '').strip()}" for h, t in sections if (t or "").strip())
    front = yaml.safe_dump(meta, sort_keys=False, allow_unicode=True, width=1000)
    return pid, f"---\n{front}---\n\n{body}\n"


# --------------------------------------------------------------------------- volunteered compute
def _num(text: str, default: float = 0) -> float:
    m = re.search(r"\d+(?:\.\d+)?", (text or "").replace(",", ""))
    return float(m.group(0)) if m else default


def parse_compute(title: str, body: str) -> dict:
    """A "compute: ..." (or older "gpu: ...") registration issue -> what is offered. Only hardware, never names."""
    f = parse_issue_form(body)
    gpu_model = f.get("gpu model", "").strip()
    n_gpus = int(_num(f.get("number of gpus") or f.get("how many gpus") or ("1" if gpu_model else "0")))
    if re.match(r"^\s*gpu\s*:", title, re.I) and not gpu_model:
        gpu_model = re.sub(r"^\s*gpu\s*:\s*", "", title, flags=re.I)
        n_gpus = max(n_gpus, 1)
    if not gpu_model or gpu_model.lower() in ("none", "no gpu", "-"):
        n_gpus, gpu_model = 0, ""
    cpu = re.sub(r"\s+", " ", f.get("cpu model", "")).strip()[:60]
    return {
        "gpu_class": gpu_class(gpu_model) if n_gpus else "",
        "gpus": n_gpus,
        "cpu": cpu or "Unspecified CPU",
        "cores": int(_num(f.get("cpu cores to allocate"))),
        "ram_gb": int(_num(f.get("ram to allocate (gb)"))),
        "hours": f.get("availability", ""),
        "scope": f.get("what may run on it", ""),
    }


# --------------------------------------------------------------------------- votes
def vote_marker(pid: str) -> str:
    return f"<!-- simulateverything:problem={pid} -->"


VOTE_MARKER_RE = re.compile(r"<!-- simulateverything:problem=([a-z0-9-]+) -->")
