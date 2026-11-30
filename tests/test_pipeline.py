#!/usr/bin/env python3
"""End-to-end test of the verification pipeline and proposal checks, with a toy benchmark.

Runs without Docker or a GPU by using verify.py's --no-sandbox development mode, which is
the same code path apart from the container. Run:  python3 tests/test_pipeline.py
"""
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import textwrap
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(REPO / "tools"))
import svlib  # noqa: E402
import tally  # noqa: E402

FAILS = []


def check(cond, msg):
    print(("  ok   " if cond else "  FAIL ") + msg)
    if not cond:
        FAILS.append(msg)


def sh(cmd, **kw):
    return subprocess.run(cmd, capture_output=True, text=True, **kw)


def main():
    tmp = Path(tempfile.mkdtemp(prefix="sv-test-"))
    root = tmp / "repo"
    shutil.copytree(REPO, root, ignore=shutil.ignore_patterns(".git", "_site", "__pycache__"))

    # a toy problem, benchmark, and submission
    (root / "problems" / "toy-sum.md").write_text(textwrap.dedent("""\
        ---
        id: toy-sum
        title: Toy problem for tests
        short: Add numbers quickly and exactly.
        field: chemistry
        difficulty: 1
        benchmark: ready
        status: open
        target:
          - metric: Absolute error
            goal: ≤ 1e-9
          - metric: Speed, one CPU core
            goal: ≥ 1 sums per second
        added: 2026-12-01
        ---

        ## The short version

        A test fixture.

        ## How it gets checked

        Reference sums, with a hidden test set kept by the keepers.
        """))
    b = root / "benchmarks" / "toy-sum"
    b.mkdir(parents=True)
    (b / "run.py").write_text(textwrap.dedent("""\
        import json, sys, time, importlib.util
        a = dict(zip(sys.argv[1::2], sys.argv[2::2]))
        spec = importlib.util.spec_from_file_location("s", a["--submission"] + "/solve.py")
        m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
        xs = [float(x) for x in open(a["--data"] + "/numbers.txt").read().split()]
        t = time.perf_counter(); n = 0
        while time.perf_counter() - t < 0.2:
            got = m.total(xs); n += 1
        json.dump({"abs_error": abs(got - sum(xs)), "sums_per_second": n / (time.perf_counter() - t)},
                  open(a["--out"] + "/metrics.json", "w"))
        """))
    data = tmp / "numbers.txt"
    data.write_text(" ".join(str(i) for i in range(1000)))
    sha = hashlib.sha256(data.read_bytes()).hexdigest()
    (b / "benchmark.yml").write_text(textwrap.dedent(f"""\
        status: ready
        version: v1
        built_by: [tester]
        image: example.org/toy@sha256:{'0' * 64}
        command: [{sys.executable}, /benchmark/run.py, --submission, /submission, --data, /data, --out, /out]
        data:
          - name: numbers.txt
            url: {data.as_uri()}
            sha256: {sha}
        hardware: {{class: CPU}}
        limits: {{timeout_minutes: 2, memory_gb: 1}}
        checks:
          - {{id: exact, target: Absolute error, metric: abs_error, op: "<=", value: 1.0e-9, abs_tol: 1.0e-12}}
          - {{id: speed, target: Speed, metric: sums_per_second, op: ">=", value: 1, rel_tol: 0.5, hardware_bound: true}}
        """))
    sub = tmp / "submission"
    sub.mkdir()
    (sub / "solve.py").write_text("def total(xs):\n    return sum(xs)\n")
    (sub / "LICENSE").write_text("MIT")
    for c in (["git", "init", "-q"], ["git", "add", "."], ["git", "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "x"]):
        sh(c, cwd=sub, check=True)
    commit = sh(["git", "rev-parse", "HEAD"], cwd=sub).stdout.strip()
    (sub / "solve.py").write_text("def total(xs):\n    return sum(xs) + 0.5\n")
    sh(["git", "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qam", "bug"], cwd=sub, check=True)
    buggy = sh(["git", "rev-parse", "HEAD"], cwd=sub).stdout.strip()

    def result(claim_err, speed=100):
        p = root / "results" / "toy-sum" / "tester-20261201.yaml"
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(textwrap.dedent(f"""\
            problem: toy-sum
            handle: tester
            title: Built-in sum
            code: {sub}
            commit: {commit}
            benchmark_version: v1
            level: target
            metrics: {{abs_error: {claim_err}, sums_per_second: {speed}}}
            status: submitted
            submitted: 2026-12-01
            """))
        return p

    env = dict(os.environ, SV_ROOT=str(root), SV_TEST_ALLOW_LOCAL_CODE="1", SV_CACHE=str(tmp / "cache"))
    verify = [sys.executable, str(root / "tools" / "verify.py")]

    print("checker accepts the toy repo")
    r = sh([sys.executable, str(root / "tools" / "check.py")], cwd=root)
    check(r.returncode == 0, "tools/check.py passes with a ready benchmark and a submitted result: " + (r.stderr.strip() or r.stdout.strip().splitlines()[-1]))

    print("honest claim reproduces")
    path = result(0.0)
    w1 = tmp / "w1"
    r = sh(verify + ["run", str(path), "--no-sandbox", "--cpus", "1", "--memory", "1", "--workdir", str(w1)], env=env)
    rep = json.loads((w1 / "report.json").read_text()) if (w1 / "report.json").exists() else {}
    check(rep.get("verdict") == "reproduced", f"verdict is reproduced (got {rep.get('verdict')}; {r.stderr.strip()[-300:]})")
    check(rep.get("meets_target") is True, "target met")
    check(rep.get("mode") == "no-sandbox", "report is marked no-sandbox")
    check(rep.get("commit") == commit and len(rep.get("tree", "")) == 40, "report pins commit and tree")
    check(all(k not in json.dumps(rep) for k in (os.uname().nodename, os.environ.get("USER", "~~"), str(Path.home()))),
          "report contains no hostname, username or home path")

    check(rep.get("allocation", {}).get("cpus") == 1 and rep["allocation"]["memory_gb"] == 1, "allocation (1 core, 1 GB) is recorded")
    check(rep["hardware"]["gpus"] == [], "a CPU-only run lists no GPUs")

    print("allocations below the benchmark's needs are refused")
    r = sh(verify + ["run", str(path), "--no-sandbox", "--memory", "0", "--workdir", str(tmp / "w6")], env=env)
    check(r.returncode != 0 and ("needs 1 GB" in r.stderr or "positive" in r.stderr), "too little memory is refused")
    r = sh(verify + ["run", str(path), "--no-sandbox", "--cpus", "100000", "--workdir", str(tmp / "w7")], env=env)
    check(r.returncode != 0 and "cores" in r.stderr, "more cores than the machine has is refused")

    print("tally: seal and tamper detection")
    md = (w1 / "report.md").read_text()
    parsed = tally.extract_report(md)
    body = {k: v for k, v in parsed.items() if k != "report_sha256"}
    check(hashlib.sha256(tally.canonical(body).encode()).hexdigest() == parsed["report_sha256"], "seal verifies")
    body["verdict"] = "reproduced" if body["verdict"] != "reproduced" else "not-reproduced"
    check(hashlib.sha256(tally.canonical(body).encode()).hexdigest() != parsed["report_sha256"], "edited report is detected")

    print("a faster re-run still agrees with a conservative speed claim")
    check(next(c for c in rep["checks"] if c["id"] == "speed")["agrees"] is True, "speed claim of 100/s agrees with a faster re-run")

    print("claims that overstate the code do not reproduce")
    path = result(0.0)
    path.write_text(path.read_text().replace(commit, buggy))
    w2 = tmp / "w2"
    sh(verify + ["run", str(path), "--no-sandbox", "--workdir", str(w2)], env=env)
    rep = json.loads((w2 / "report.json").read_text())
    check(rep["verdict"] == "not-reproduced", f"overstated accuracy: verdict is not-reproduced (got {rep['verdict']})")
    path = result(0.0, speed=1e12)
    w5 = tmp / "w5"
    sh(verify + ["run", str(path), "--no-sandbox", "--workdir", str(w5)], env=env)
    rep = json.loads((w5 / "report.json").read_text())
    check(rep["verdict"] == "not-reproduced", f"overstated speed: verdict is not-reproduced (got {rep['verdict']})")

    print("wrong commit is refused")
    path = result(0.0)
    path.write_text(path.read_text().replace(commit, "f" * 40))
    r = sh(verify + ["run", str(path), "--no-sandbox", "--workdir", str(tmp / "w3")], env=env)
    check(r.returncode != 0 and "could not fetch" in r.stderr, "refuses a commit that doesn't exist")

    print("tampered data is refused")
    path = result(0.0)
    data.write_text("1 2 3")
    shutil.rmtree(tmp / "cache", ignore_errors=True)
    r = sh(verify + ["run", str(path), "--no-sandbox", "--workdir", str(tmp / "w4")], env=env)
    check(r.returncode != 0 and "sha256" in r.stderr, "refuses data with the wrong checksum")

    print("--no-sandbox reports can't be posted")
    r = sh(verify + ["run", "1", "--no-sandbox", "--post"], env=dict(env, SV_REPO="x/y", PATH="/nonexistent"))
    check(r.returncode != 0, "refused")

    print("a result can carry its own check recipe (no shared check kit needed)")
    data.write_text(" ".join(str(i) for i in range(1000)))
    shutil.copy(b / "run.py", sub / "check.py")
    sh(["git", "checkout", "-q", commit], cwd=sub, check=True)
    sh(["git", "add", "check.py"], cwd=sub, check=True)
    sh(["git", "-c", "user.name=t", "-c", "user.email=t@t", "commit", "-qm", "check"], cwd=sub, check=True)
    with_check = sh(["git", "rev-parse", "HEAD"], cwd=sub).stdout.strip()
    shutil.rmtree(b)
    p = root / "results" / "toy-sum" / "tester-20261201.yaml"
    p.write_text(textwrap.dedent(f"""\
        problem: toy-sum
        handle: tester
        title: Built-in sum
        code: {sub}
        commit: {with_check}
        level: target
        metrics: {{abs_error: 0.0, sums_per_second: 100}}
        status: submitted
        submitted: 2026-12-01
        check:
          image: example.org/toy@sha256:{'0' * 64}
          command: [{sys.executable}, /submission/check.py, --submission, /submission, --data, /data, --out, /out]
          data:
            - name: numbers.txt
              url: {data.as_uri()}
              sha256: {hashlib.sha256(data.read_bytes()).hexdigest()}
          hardware: {{class: CPU}}
          limits: {{timeout_minutes: 2, memory_gb: 1}}
          checks:
            - {{id: exact, target: Absolute error, metric: abs_error, op: "<=", value: 1.0e-9, abs_tol: 1.0e-12}}
        """))
    shutil.rmtree(tmp / "cache", ignore_errors=True)
    r = sh([sys.executable, str(root / "tools" / "check.py")], cwd=root)
    check(r.returncode == 0, "tools/check.py accepts a result with an inline check: block")
    r = sh(verify + ["run", str(p), "--no-sandbox", "--workdir", str(tmp / "w5"), "--cpus", "1", "--memory", "1"], env=env)
    rep = json.loads((tmp / "w5" / "report.json").read_text()) if (tmp / "w5" / "report.json").exists() else {}
    check(rep.get("verdict") == "reproduced", f"inline check reproduces (got {rep.get('verdict')}; {r.stderr.strip()[-300:]})")
    check(str(rep.get("benchmark_version", "")).startswith("inline-"), "report records which inline recipe ran")

    print("proposal checks")
    import build
    fields = {f["id"]: f for f in build.load_yaml(REPO / "fields.yml")}
    problems = build.load_problems(fields)
    good = {"title": "Linear-scaling GW band gaps", "field": "Materials", "summary": "Band gaps as accurate as GW for 1,000-atom cells in an hour.",
            "short": " ".join(["Band gaps decide what a material does with light and current."] * 12),
            "target": "Band gaps vs experiment, 50 hidden semiconductors | MAE ≤ 0.2 eV\nWall time, 1,000 atoms, one 8-GPU node | ≤ 1 hour",
            "benchmark": "Reference experimental gaps, with a hidden test set chosen after code is frozen.",
            "references": "https://example.org/paper", "difficulty": "70"}
    bad = dict(good, target="Make it faster | a lot faster", benchmark="We'll see.")
    g = svlib.summarize_checks(svlib.check_proposal(good, fields, problems))
    bd = svlib.check_proposal(bad, fields, problems)
    check(g["ok"] and g["fail"] == 0, f"a good proposal passes ({g})")
    check(not svlib.summarize_checks(bd)["ok"], "a vague proposal fails: " + "; ".join(c["label"] for c in bd if c["level"] == "fail"))
    dup = dict(good, title="Coupled-cluster accuracy at force-field speed", summary="A machine-learned interatomic potential as accurate as CCSD(T)")
    check(any(c["label"] == "Possible duplicate" for c in svlib.check_proposal(dup, fields, problems)), "a duplicate is flagged")
    pid, text = svlib.proposal_to_markdown(good, fields, "someone", 7)
    (root / "problems" / f"{pid}.md").write_text(text)
    try:
        build.ROOT, saved = root, build.ROOT
        build.load_problems(fields)
        check(True, f"an approved proposal becomes a valid problem file ({pid}.md)")
    except build.DataError as e:
        check(False, f"generated problem file is invalid: {e}")
    finally:
        build.ROOT = saved

    shutil.rmtree(tmp, ignore_errors=True)
    print(f"\n{'All passed.' if not FAILS else str(len(FAILS)) + ' failed.'}")
    sys.exit(1 if FAILS else 0)


if __name__ == "__main__":
    main()
