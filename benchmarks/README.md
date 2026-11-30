# Shared check kits (optional)

Most results carry their own `check:` recipe (see `results/_template.yaml`), and nothing here is
needed to start building or to submit. A shared check kit is worth adding when several checkers
would otherwise repeat the same reference runs: it turns a problem's target table into a command
that prints numbers, with reference data everyone can reuse. A result uses one by setting
`benchmark_version` instead of a `check:` block. The format is the same as a `check:` block.

Each lives in `benchmarks/<problem-id>/`:

| File | What it holds |
|---|---|
| `benchmark.yml` | The machine-readable spec (below). `tools/check.py` validates it. |
| `README.md` | What is measured, how, and why, in plain words. |
| `DATA.md` | Where every reference number comes from: program, version, inputs, licence, cross-checks. |
| `run.py` (or similar) | The harness. Reads `/submission` and `/data`, writes `/out/metrics.json`. |

## How it runs

`tools/verify.py` runs the benchmark inside the container `image` with:

- `/submission` — the submitted code at the stated commit (read-only)
- `/benchmark` — this directory (read-only)
- `/data/<name>` — each data file, checksum-verified (read-only)
- `/out` — the only writable place; the harness must write `/out/metrics.json`, a flat JSON object of numbers
- no network, read-only root filesystem, non-root user, all capabilities dropped, limits from `limits:`

So the image must already contain everything the harness and typical submissions need. A submission
may name its own `image` (pinned by digest) instead; the harness then runs inside that.

## benchmark.yml

```yaml
status: ready                 # draft | ready
version: v1                   # bump whenever data, harness or checks change
built_by: [handle-1, handle-2]
keepers: [handle-1, maintainer]   # who holds and runs the hidden test set
image: ghcr.io/simulateverything/ccsdt-mlip-bench@sha256:<64 hex>
command: [python, /benchmark/run.py, --submission, /submission, --data, /data, --out, /out]
data:
  - name: dev.tar.zst
    url: https://zenodo.org/records/<id>/files/dev.tar.zst
    sha256: <64 hex>
hardware:
  class: H100                 # speed checks only count on this class (a GPU class, a CPU model, or CPU)
  gpus: 1                     # speed checks only count with exactly this many GPUs
  cpus: 16                    # optional: speed checks only count with exactly this many cores allocated
  min_cpus: 4                 # optional: refuse to run with fewer cores
limits:
  timeout_minutes: 240
  memory_gb: 64               # verifiers must allocate at least this much
checks:                       # one per line of the problem's target table
  - id: conformer_mae
    target: Relative conformer and reaction energies vs CCSD(T)/CBS
    metric: conformer_mae_kcal_mol     # key in metrics.json
    op: "<="                           # <=, <, >=, >, ==
    value: 0.5
    abs_tol: 0.01                      # how much worse than the claim a re-run may measure and still agree
  - id: speed
    target: Speed, 100,000-atom solvated system, one H100-class GPU
    metric: atom_steps_per_second
    op: ">="
    value: 1.0e7
    rel_tol: 0.10
    hardware_bound: true
```

## Hidden test sets

Keep them out of git. Either the `keepers` hold them and run accepted results on them (which
upgrades a result to *verified*), or the README explains how fresh hidden data is generated after a
submission's code is frozen. Verifiers never receive hidden data.

## Before marking it ready

- Cross-check reference data between two independent programs wherever possible; say where you couldn't.
- Run the harness on at least one baseline (an existing open code) and record its numbers in README.md.
- Run `python3 tools/check.py`.

## How a re-run is compared with the claim

A claim is a bound in the direction of the target. For a `<=` check, a re-run agrees if it measures
no more than the claimed value plus the tolerance; for `>=`, no less than the claim minus the
tolerance; for `==`, within the tolerance either way. A re-run that does better than claimed agrees.
Tolerance is `max(abs_tol, rel_tol × |claimed|)`. Set it from how much the harness's numbers vary
between runs on identical hardware: measure that before marking the benchmark ready.
