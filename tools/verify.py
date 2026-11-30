#!/usr/bin/env python3
"""Re-run a submitted result in a sandbox and write a verification report.

  python3 tools/verify.py doctor                    # check Docker/Podman, GPU, gh
  python3 tools/verify.py plan 123                  # show exactly what would run, run nothing
  python3 tools/verify.py run 123                   # verify result pull request #123
  python3 tools/verify.py run 123 --cpus 16 --memory 64 --gpus 0   # choose what to allocate
  python3 tools/verify.py run 123 --post            # ...and post the report after you confirm
  python3 tools/verify.py run results/<id>/<f>.yaml --local   # authors: run your own result the same way

What it does
  1. Reads the result record (from a pull request, or a local file) and its check: block, the
     author's recipe for re-running it (or a shared check kit in benchmarks/<id>/, if one exists).
  2. Fetches the submitted code at the exact commit (and checks the SHA), downloads the
     reference data and checks every sha256, and pulls the container image by digest.
  3. Runs the check command in a locked-down container:
       no network, read-only filesystem, read-only code and data, non-root user,
       all Linux capabilities dropped, no new privileges, limits on memory, processes and time,
       only the CPU cores, memory and GPUs you choose, and none of your environment variables or files.
  4. Compares every measurement with the author's claim (within the stated tolerance)
     and with the target, and writes a report with hashes of everything that ran.
  This reproduces the author's numbers. Checkers should also test the code on inputs of their
  own choosing (see start.txt, CHECK A RESULT); that part is up to them and their agent.

Privacy
  The report contains: what you allocated (cores, memory, GPUs), GPU model and memory, driver version,
  CPU model, total core count, total RAM (rounded), OS name, container runtime version, wall time,
  hashes and measurements. It never contains your
  hostname, username, IP address, file paths, serial numbers or GPU UUIDs. Nothing is posted
  unless you pass --post and confirm.
"""
from __future__ import annotations

import argparse
import base64
import datetime as dt
import hashlib
import json
import os
import platform
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.request
import uuid
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import svlib  # noqa: E402

ROOT = Path(os.environ.get("SV_ROOT") or Path(__file__).resolve().parent.parent)
TOOL_VERSION = "1"
CACHE = Path(os.environ.get("SV_CACHE", Path.home() / ".cache" / "simulateverything"))


def die(msg: str, code: int = 2):
    print(f"verify: {msg}", file=sys.stderr)
    sys.exit(code)


def sh(cmd: list[str], **kw) -> subprocess.CompletedProcess:
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def site_repo() -> str:
    cfg = yaml.safe_load((ROOT / "site.yml").read_text())
    return os.environ.get("SV_REPO") or cfg["repo"]


# --------------------------------------------------------------------------- inputs
def load_target(target: str, repo: str) -> dict:
    """Returns {'result': dict, 'source': str, 'pr': int|None, 'author': str|None}."""
    if re.fullmatch(r"#?\d+", target):
        n = int(target.lstrip("#"))
        if not shutil.which("gh"):
            die("the GitHub CLI (gh) is needed to read pull requests")
        pr = json.loads(sh(["gh", "api", f"repos/{repo}/pulls/{n}"], check=True).stdout)
        files = json.loads(sh(["gh", "api", f"repos/{repo}/pulls/{n}/files?per_page=100"], check=True).stdout)
        res = [f for f in files if re.fullmatch(r"results/[a-z0-9-]+/[^/]+\.yaml", f["filename"]) and f["status"] != "removed"]
        if len(res) != 1:
            die(f"pull request #{n} must add exactly one results/<id>/<file>.yaml (found {len(res)})")
        head = pr["head"]
        content = json.loads(sh(["gh", "api", f"repos/{head['repo']['full_name']}/contents/{res[0]['filename']}?ref={head['sha']}"],
                                check=True).stdout)
        result = yaml.safe_load(base64.b64decode(content["content"]).decode())
        return {"result": result, "source": res[0]["filename"], "pr": n, "author": pr["user"]["login"]}
    path = Path(target)
    if not path.exists():
        die(f"no such file or pull request: {target}")
    return {"result": yaml.safe_load(path.read_text()), "source": str(path), "pr": None, "author": None}


def load_check(r: dict) -> tuple[dict, Path]:
    """The recipe for re-running a result: its own `check:` block, or a shared check kit in benchmarks/<id>/."""
    if isinstance(r.get("check"), dict):
        spec = dict(r["check"])
        spec.setdefault("status", "ready")
        spec.setdefault("built_by", [r.get("handle", "author")])
        spec["version"] = svlib.check_version(r)
        errs = svlib.validate_benchmark(spec, "check")
        if errs:
            die("the result's check: block is invalid:\n  " + "\n  ".join(errs))
        return spec, Path(tempfile.mkdtemp(prefix="sv-check-"))
    pid = r["problem"]
    d = ROOT / "benchmarks" / pid
    spec_path = d / "benchmark.yml"
    if not spec_path.exists():
        die(f"this result has no check: block saying how to re-run it, and problem '{pid}' has no shared check kit "
            f"(benchmarks/{pid}/benchmark.yml). Ask the author to add a check: block (see results/_template.yaml).")
    spec = yaml.safe_load(spec_path.read_text())
    errs = svlib.validate_benchmark(spec, str(spec_path.relative_to(ROOT)))
    if errs:
        die("benchmark spec is invalid:\n  " + "\n  ".join(errs))
    return spec, d


def check_result_fields(r: dict):
    for k in ("problem", "handle", "code", "commit", "metrics"):
        if k not in r:
            die(f"result is missing '{k}'")
    if not isinstance(r.get("check"), dict) and "benchmark_version" not in r:
        die("result needs a check: block (how to re-run it), or a benchmark_version for a shared check kit")
    if not re.fullmatch(r"[0-9a-f]{40}", str(r["commit"])):
        die("result commit must be a full 40-character SHA")
    if r.get("image") and not svlib.PINNED_IMAGE.match(str(r["image"])):
        die("result image must be pinned by digest")
    if not re.match(r"^https://", str(r["code"])) and not os.environ.get("SV_TEST_ALLOW_LOCAL_CODE"):
        die("code must be an https URL to a public git repository")


def dir_hash(path: Path) -> str:
    h = hashlib.sha256()
    for p in sorted(path.rglob("*")):
        if p.is_file() and ".git" not in p.parts:
            h.update(str(p.relative_to(path)).encode() + b"\0")
            h.update(hashlib.sha256(p.read_bytes()).hexdigest().encode() + b"\n")
    return h.hexdigest()


def file_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


# --------------------------------------------------------------------------- environment
def find_runtime(pref: str | None) -> str | None:
    for rt in ([pref] if pref else ["docker", "podman"]):
        if rt and shutil.which(rt):
            return rt
    return None


def hardware_info(gpus: list[str]) -> dict:
    """Facts about this machine. Only the GPUs in `gpus` (indices) are listed; [] means none."""
    info = {"gpus": [], "driver": None, "cpu": None, "cpu_cores": os.cpu_count(), "ram_gb": None,
            "os": platform.system(), "arch": platform.machine()}
    if shutil.which("nvidia-smi"):
        q = sh(["nvidia-smi", "--query-gpu=index,name,memory.total,driver_version", "--format=csv,noheader,nounits"])
        for line in q.stdout.strip().splitlines():
            parts = [x.strip() for x in line.split(",")]
            if len(parts) == 4 and parts[0] in gpus:
                info["gpus"].append({"name": parts[1], "memory_mib": int(float(parts[2])), "class": svlib.gpu_class(parts[1])})
                info["driver"] = parts[3]
    elif shutil.which("rocm-smi") and gpus:
        q = sh(["rocm-smi", "--showproductname", "--json"])
        try:
            for k, v in json.loads(q.stdout).items():
                name = v.get("Card series") or v.get("Card model") or "AMD GPU"
                info["gpus"].append({"name": name, "memory_mib": None, "class": svlib.gpu_class(name)})
        except Exception:
            pass
    try:
        for line in Path("/proc/cpuinfo").read_text().splitlines():
            if line.startswith("model name"):
                info["cpu"] = line.split(":", 1)[1].strip()
                break
        for line in Path("/proc/meminfo").read_text().splitlines():
            if line.startswith("MemTotal"):
                info["ram_gb"] = round(int(line.split()[1]) / 1024 / 1024)
                break
    except OSError:
        info["cpu"] = platform.processor() or None
    return info


def cmd_doctor(args):
    ok = True
    rt = find_runtime(args.runtime)
    print(f"container runtime : {rt or 'MISSING (install Docker or Podman)'}")
    ok &= bool(rt)
    if rt:
        print(f"  version         : {sh([rt, '--version']).stdout.strip()}")
    hw = hardware_info([str(i) for i in range(16)])
    print(f"CPU               : {hw['cpu'] or 'unknown'}, {hw['cpu_cores']} cores, {hw['ram_gb']} GB RAM")
    print(f"GPUs              : {', '.join(g['name'] for g in hw['gpus']) or 'none found'}")
    if rt == "docker" and hw["gpus"]:
        r = sh(["docker", "info", "--format", "{{json .Runtimes}}"])
        has = "nvidia" in r.stdout
        print(f"  nvidia runtime  : {'yes' if has else 'not found (install the NVIDIA Container Toolkit)'}")
    print(f"gh signed in      : {'yes' if shutil.which('gh') and sh(['gh', 'auth', 'status']).returncode == 0 else 'no (needed for --post)'}")
    print(f"cache             : {CACHE}")
    print("\nReady." if ok else "\nNot ready yet.")
    return 0 if ok else 1


# --------------------------------------------------------------------------- the run
def fetch_code(url: str, sha: str, dest: Path):
    dest.mkdir(parents=True)
    for c in (["git", "init", "-q"], ["git", "remote", "add", "origin", url],
              ["git", "fetch", "-q", "--depth", "1", "origin", sha], ["git", "checkout", "-q", "FETCH_HEAD"]):
        r = sh(c, cwd=dest)
        if r.returncode:
            die(f"could not fetch {url} at {sha}: {r.stderr.strip()}")
    head = sh(["git", "rev-parse", "HEAD"], cwd=dest).stdout.strip()
    if head != sha:
        die(f"fetched commit {head} does not match the claimed {sha}")
    tree = sh(["git", "rev-parse", "HEAD^{tree}"], cwd=dest).stdout.strip()
    has_license = any(p.name.upper().startswith(("LICENSE", "LICENCE", "COPYING")) for p in dest.iterdir())
    return tree, has_license


def fetch_data(spec: dict) -> list[tuple[str, Path, str]]:
    out = []
    for d in spec.get("data") or []:
        target = CACHE / "data" / d["sha256"] / d["name"]
        if not target.exists():
            target.parent.mkdir(parents=True, exist_ok=True)
            tmp = target.with_suffix(".part")
            print(f"  downloading {d['name']} …", file=sys.stderr)
            with urllib.request.urlopen(d["url"], timeout=60) as r, open(tmp, "wb") as f:
                shutil.copyfileobj(r, f, 1 << 20)
            tmp.rename(target)
        got = file_sha256(target)
        if got != d["sha256"]:
            target.unlink()
            die(f"data file {d['name']} has sha256 {got}, expected {d['sha256']}")
        out.append((d["name"], target, got))
    return out


def container_cmd(rt, name, image, spec, code, bench_dir, out, data, gpus, pid, cpus, memory_gb):
    lim = spec.get("limits") or {}
    cmd = [rt, "run", "--rm", "--name", name,
           "--network", "none", "--read-only", "--tmpfs", "/tmp:rw,exec,size=16g",
           "--cap-drop", "ALL", "--security-opt", "no-new-privileges",
           "--pids-limit", str(int(lim.get("pids", 4096))),
           "--cpus", str(cpus), "--memory", f"{memory_gb}g", "--memory-swap", f"{memory_gb}g",
           "--shm-size", f"{min(int(lim.get('shm_gb', 8)), memory_gb)}g",
           "--user", "65534:65534", "--workdir", "/tmp",
           "-e", "HOME=/tmp", "-e", f"SV_PROBLEM={pid}", "-e", f"SV_GPU_COUNT={len(gpus)}",
           "-e", f"SV_CPUS={cpus}", "-e", f"OMP_NUM_THREADS={int(cpus)}", "-e", f"SV_MEMORY_GB={memory_gb}",
           "-v", f"{code}:/submission:ro", "-v", f"{bench_dir}:/benchmark:ro", "-v", f"{out}:/out:rw"]
    for n, path, _ in data:
        cmd += ["-v", f"{path}:/data/{n}:ro"]
    if gpus:
        if rt == "docker":
            cmd += ["--gpus", f'"device={",".join(gpus)}"']
        else:
            for g in gpus:
                cmd += ["--device", f"nvidia.com/gpu={g}"]
    return cmd + [image] + list(spec["command"])


def evaluate(spec: dict, claimed: dict, measured: dict, hw: dict, alloc: dict) -> tuple[list, str, object]:
    want = spec.get("hardware") or {}
    hw_class = str(want.get("class", "")).upper()
    classes = {g["class"].upper() for g in hw["gpus"]}
    if classes:
        hw_match = hw_class in classes or any(hw_class in c for c in classes)
    else:  # CPU-only run: class "CPU" matches any CPU, otherwise match the CPU model (e.g. "EPYC 9654")
        hw_match = hw_class == "CPU" or (bool(hw_class) and hw_class in (hw.get("cpu") or "").upper())
    if want.get("gpus") and len(hw["gpus"]) != int(want["gpus"]):
        hw_match = False
    if want.get("cpus") and float(alloc["cpus"]) != float(want["cpus"]):
        hw_match = False
    rows = []
    for c in spec["checks"]:
        m = measured.get(c["metric"])
        row = {"id": c["id"], "metric": c["metric"], "op": c["op"], "value": c["value"],
               "hardware_bound": bool(c.get("hardware_bound")), "measured": m}
        if not isinstance(m, (int, float)) or isinstance(m, bool):
            row.update(meets=False, counted=False, agrees=None, note="missing from the benchmark output")
            rows.append(row)
            continue
        row["meets"] = svlib.compare(c["op"], float(m), float(c["value"]))
        row["counted"] = not row["hardware_bound"] or hw_match
        cl = claimed.get(c["metric"])
        if isinstance(cl, (int, float)) and not isinstance(cl, bool):
            tol = max(float(c.get("abs_tol", 0)), float(c.get("rel_tol", 0)) * abs(float(cl)))
            # A claim is a bound in the direction of the target: "error <= 0.4" is not contradicted by a
            # re-run that measures 0.3, and "speed >= 1e6" is not contradicted by 1.2e6.
            if c["op"] in (">=", ">"):
                agrees = float(m) >= float(cl) - tol
            elif c["op"] in ("<=", "<"):
                agrees = float(m) <= float(cl) + tol
            else:
                agrees = abs(float(m) - float(cl)) <= tol
            row.update(claimed=cl, tolerance=tol, agrees=agrees)
        else:
            row.update(claimed=None, agrees=None)
        if not row["counted"]:
            row["note"] = (f"hardware-bound; measured on {', '.join(sorted(classes)) or hw.get('cpu')} with "
                           f"{alloc['cpus']} cores, benchmark needs {hw_class}"
                           + (f" with {want['cpus']} cores" if want.get("cpus") else ""))
        rows.append(row)
    compared = [r for r in rows if r["counted"] and r["agrees"] is not None]
    if any(r["measured"] is None for r in rows):
        verdict = "error"
    elif compared and all(r["agrees"] for r in compared):
        verdict = "reproduced"
    elif compared:
        verdict = "not-reproduced"
    else:
        verdict = "error"
    meets = all(r["meets"] for r in rows) if all(r["counted"] for r in rows) else "unknown on this hardware"
    return rows, verdict, meets


def canonical(obj) -> str:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def seal(report: dict) -> dict:
    report = {k: v for k, v in report.items() if k != "report_sha256"}
    report["report_sha256"] = hashlib.sha256(canonical(report).encode()).hexdigest()
    return report


def run(args, plan_only=False):
    repo = site_repo()
    t = load_target(args.target, repo)
    r = t["result"]
    check_result_fields(r)
    pid = r["problem"]
    spec, bench_dir = load_check(r)
    if str(spec["version"]) != svlib.check_version(r):
        die(f"result was measured with check kit version {r.get('benchmark_version')}, current is {spec['version']}")
    image = r.get("image") or spec["image"]
    gpus = [g.strip() for g in args.gpus.split(",")] if args.gpus else []
    host_cores = os.cpu_count() or 1
    want_hw, lim = spec.get("hardware") or {}, spec.get("limits") or {}
    cpus = args.cpus if args.cpus is not None else (want_hw.get("cpus") or host_cores)
    memory_gb = int(args.memory if args.memory is not None else (lim.get("memory_gb") or 16))
    if cpus <= 0 or memory_gb <= 0:
        die("--cpus and --memory must be positive")
    host_ram = hardware_info([])["ram_gb"]
    if cpus > host_cores:
        die(f"you asked for {cpus} cores; this machine has {host_cores}")
    if host_ram and memory_gb > host_ram:
        die(f"you asked for {memory_gb} GB; this machine has about {host_ram} GB")
    if lim.get("memory_gb") and memory_gb < int(lim["memory_gb"]):
        die(f"this benchmark needs {lim['memory_gb']} GB of memory; you allocated {memory_gb} GB (use --memory)")
    if want_hw.get("min_cpus") and cpus < int(want_hw["min_cpus"]):
        die(f"this benchmark needs at least {want_hw['min_cpus']} cores; you allocated {cpus} (use --cpus)")
    if want_hw.get("gpus") and len(gpus) < int(want_hw["gpus"]):
        print(f"note: this benchmark is timed on {want_hw['gpus']} GPU(s); with {len(gpus)}, speed checks won't count "
              f"(accuracy checks still do). Choose GPUs with --gpus.", file=sys.stderr)
    alloc = {"cpus": cpus, "memory_gb": memory_gb, "gpus": len(gpus)}
    rt = None if args.no_sandbox else find_runtime(args.runtime)
    if not args.no_sandbox and not rt:
        die("Docker or Podman is required. (Benchmark authors testing locally can use --no-sandbox; such reports never count.)")
    timeout_s = float(spec["limits"]["timeout_minutes"]) * 60

    print(f"Result      : {t['source']}" + (f" (pull request #{t['pr']} by @{t['author']})" if t["pr"] else ""))
    print(f"Problem     : {pid}   benchmark {spec['version']}, hardware class {spec['hardware']['class']}")
    print(f"Code        : {r['code']} @ {r['commit']}")
    print(f"Image       : {image}")
    print(f"Command     : {' '.join(spec['command'])}")
    print(f"Data        : {', '.join(d['name'] for d in spec.get('data') or []) or 'none'}")
    print(f"Allocation  : {cpus} CPU cores, {memory_gb} GB memory, GPUs {', '.join(gpus) or 'none'}   time limit {spec['limits']['timeout_minutes']} min")
    print(f"Sandbox     : {'NONE (--no-sandbox: development only, report will not count)' if args.no_sandbox else rt + ', no network, read-only, non-root, capabilities dropped'}")
    if plan_only:
        return 0

    work = Path(args.workdir or tempfile.mkdtemp(prefix="sv-verify-"))
    code = work / "submission"
    out = work / "out"
    if code.exists():
        shutil.rmtree(code)
    out.mkdir(parents=True, exist_ok=True)
    os.chmod(out, 0o777)
    tree, has_license = fetch_code(r["code"], r["commit"], code)
    data = fetch_data(spec)
    bench_hash = dir_hash(bench_dir)
    hw = hardware_info(gpus)
    runtime_version = sh([rt, "--version"]).stdout.strip() if rt else None
    image_id = None
    if rt:
        if sh([rt, "pull", image]).returncode:
            die(f"could not pull {image}")
        image_id = sh([rt, "image", "inspect", "--format", "{{.Id}}", image]).stdout.strip()

    name = f"sv-verify-{uuid.uuid4().hex[:12]}"
    if args.no_sandbox:
        env = {"PATH": os.environ.get("PATH", ""), "HOME": str(work), "SV_PROBLEM": pid, "SV_GPU_COUNT": str(len(gpus)),
               "SV_CPUS": str(cpus), "OMP_NUM_THREADS": str(int(cpus)), "SV_MEMORY_GB": str(memory_gb)}
        mapping = {"/submission": str(code), "/benchmark": str(bench_dir), "/out": str(out), "/data": str(work / "data")}
        (work / "data").mkdir(exist_ok=True)
        for n, path, _ in data:
            link = work / "data" / n
            if not link.exists():
                link.symlink_to(path)
        cmd = []
        for a in spec["command"]:
            for k, v in mapping.items():
                if a == k or a.startswith(k + "/"):
                    a = v + a[len(k):]
            cmd.append(a)
        cwd = str(work)
    else:
        env, cwd = None, None
        cmd = container_cmd(rt, name, image, spec, code, bench_dir, out, data, gpus, pid, cpus, memory_gb)

    print("\nRunning …", file=sys.stderr)
    t0 = time.monotonic()
    timed_out = False
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout_s, env=env, cwd=cwd)
        rc, log = proc.returncode, (proc.stdout + proc.stderr)
    except subprocess.TimeoutExpired as e:
        timed_out, rc = True, None
        log = (e.stdout or "") + (e.stderr or "") if isinstance(e.stdout, str) else ""
        if rt:
            sh([rt, "kill", name])
    wall = round(time.monotonic() - t0, 1)

    measured, problem = {}, None
    mfile = out / "metrics.json"
    if timed_out:
        problem = f"timed out after {spec['limits']['timeout_minutes']} minutes"
    elif rc != 0:
        problem = f"benchmark exited with code {rc}"
    elif not mfile.exists():
        problem = "benchmark wrote no /out/metrics.json"
    else:
        try:
            measured = json.loads(mfile.read_text())
            if not isinstance(measured, dict):
                raise ValueError("not an object")
        except ValueError as e:
            problem = f"metrics.json is not a JSON object ({e})"
            measured = {}
    rows, verdict, meets = evaluate(spec, r.get("metrics") or {}, measured, hw, alloc)
    if problem:
        verdict = "error"

    report = seal({
        "simulateverything_report": 1,
        "tool_version": TOOL_VERSION,
        "created": dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "mode": "no-sandbox" if args.no_sandbox else "sandbox",
        "self_run": bool(args.local),
        "pull_request": t["pr"],
        "result_file": t["source"],
        "problem": pid,
        "author": r["handle"],
        "code": r["code"], "commit": r["commit"], "tree": tree, "licence_file": has_license,
        "image": image, "image_id": image_id,
        "benchmark_version": spec["version"], "benchmark_sha256": bench_hash,
        "data_sha256": {n: s for n, _, s in data},
        "hardware": hw, "allocation": alloc, "runtime": runtime_version,
        "wall_seconds": wall, "problem_running": problem,
        "metrics": measured, "checks": rows,
        "verdict": verdict, "meets_target": meets,
    })
    rpath = work / "report.json"
    rpath.write_text(json.dumps(report, indent=1, ensure_ascii=False))
    (work / "log.txt").write_text(log[-200_000:])
    md = render(report, log)
    (work / "report.md").write_text(md)
    print("\n" + md)
    print(f"\nSaved: {rpath}\n       {work / 'log.txt'} (full log, kept on your machine)", file=sys.stderr)

    if args.post:
        if args.no_sandbox or args.local:
            die("reports from --no-sandbox or --local runs can't be posted as verifications")
        if not t["pr"]:
            die("--post needs a pull request number")
        me = sh(["gh", "api", "user", "--jq", ".login"]).stdout.strip()
        if me == t["author"]:
            die("you opened this pull request; verifications must come from someone else")
        if not args.yes:
            ans = input(f"\nPost this report to pull request #{t['pr']} as @{me}? [y/N] ").strip().lower()
            if ans not in ("y", "yes"):
                print("Not posted.")
                return 0
        p = sh(["gh", "pr", "comment", str(t["pr"]), "-R", repo, "--body-file", str(work / "report.md")])
        if p.returncode:
            die(p.stderr.strip())
        print("Posted.")
    return 0 if verdict == "reproduced" else 1


def render(rep: dict, log: str) -> str:
    v = {"reproduced": "✅ Reproduced", "not-reproduced": "❌ Not reproduced", "error": "⚠️ Could not complete"}[rep["verdict"]]
    hw, al = rep["hardware"], rep.get("allocation") or {}
    gpus = ", ".join(g["name"] for g in hw["gpus"]) or "no GPU"
    lines = [
        "### Verification report",
        "",
        f"**{v}** · problem `{rep['problem']}` · benchmark {rep['benchmark_version']} · {rep['wall_seconds']} s",
        "",
        f"Ran on {gpus} · {hw.get('cpu') or 'unknown CPU'}, {al.get('cpus')} of {hw.get('cpu_cores')} cores · "
        f"{al.get('memory_gb')} GB of {hw.get('ram_gb')} GB RAM",
        "",
        "| Check | Target | Claimed | Measured | Agrees | Meets target |",
        "|---|---|---|---|---|---|",
    ]
    for c in rep["checks"]:
        agrees = "–" if c.get("agrees") is None else ("yes" if c["agrees"] else "**no**")
        meets = ("yes" if c["meets"] else "no") + ("" if c["counted"] else " (other hardware)")
        lines.append(f"| `{c['id']}` | {c['op']} {c['value']} | {c.get('claimed', '–')} | {c['measured']} | {agrees} | {meets} |")
    if rep["problem_running"]:
        lines += ["", f"Problem: {rep['problem_running']}"]
    tail = "\n".join(log.strip().splitlines()[-25:]).replace("```", "'''")
    lines += ["", "<details><summary>Last lines of the benchmark’s output</summary>", "", "```", tail, "```", "</details>",
              "", "<details><summary>Machine-readable report</summary>", "", "```json",
              json.dumps(rep, indent=1, ensure_ascii=False), "```", "</details>", "",
              "<sub>Made with tools/verify.py. Runs sandboxed: no network, read-only, non-root.</sub>"]
    return "\n".join(lines)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("doctor", help="check this machine is ready")
    d.add_argument("--runtime", choices=["docker", "podman"])
    for name in ("plan", "run"):
        p = sub.add_parser(name)
        p.add_argument("target", help="pull request number, or path to a result YAML")
        p.add_argument("--gpus", help="GPU indices to use, e.g. 0 or 0,1 (default: none)")
        p.add_argument("--cpus", type=float, help="CPU cores to allocate (default: the benchmark's, else all)")
        p.add_argument("--memory", type=int, help="memory to allocate in GB (default: the benchmark's limit)")
        p.add_argument("--runtime", choices=["docker", "podman"])
        p.add_argument("--workdir", help="where to keep the run (default: a new temp dir)")
        p.add_argument("--local", action="store_true", help="you are the author, checking your own result")
        p.add_argument("--no-sandbox", action="store_true", help="development only: run without a container; never counts")
        if name == "run":
            p.add_argument("--post", action="store_true", help="post the report to the pull request (asks first)")
            p.add_argument("--yes", action="store_true", help="with --post: don't ask")
    args = ap.parse_args()
    if args.cmd == "doctor":
        sys.exit(cmd_doctor(args))
    sys.exit(run(args, plan_only=args.cmd == "plan"))


if __name__ == "__main__":
    main()
