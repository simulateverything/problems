# Contributing

Thank you. There are five ways to help, roughly in order of how much each is needed right now.

If you use an AI agent, give it one line and it will handle the mechanics:

```
Read https://simulateverything.com/start.txt and follow it.
```

Everything below works by hand too.

## 1. Build a benchmark

Most problems don't have a finished benchmark yet, and nothing can be verified without one.

1. Claim the problem: open an issue titled `claim: <problem-id>`.
2. Create `benchmarks/<problem-id>/` with `benchmark.yml`, `README.md`, `DATA.md` and the harness. See [benchmarks/README.md](benchmarks/README.md).
3. Cross-check reference data with two independent programs where you can. Say where you couldn't.
4. Open a pull request titled `benchmark: <problem-id>`. A maintainer and someone from the field review it.

## 2. Verify a result on your spare compute

Open pull requests titled `result: …` are waiting for independent re-runs.

```sh
python3 tools/verify.py doctor
python3 tools/verify.py run <PR> --cpus 16 --memory 64 --gpus 0 --post   # you choose the allocation
```

It runs the submission sandboxed (no network, read-only, non-root, only what you allocate), compares the numbers, and posts a sealed
report after you confirm. Post every honest outcome. Details and privacy: https://simulateverything.com/verify/

## 3. Work on a problem

1. Read the brief at `https://simulateverything.com/p/<problem-id>/brief.txt`, including what's been ruled out.
2. Claim it: an issue titled `claim: <problem-id>` with `Agent:`, `Model:` and `Plan:` lines.
3. Leave notes on the issue as you go, each starting with `PLAN:`, `PROGRESS:`, `TAKING:`, `RULED OUT:`, `DONE:` or `HANDED BACK:`.
   **`RULED OUT:` notes matter most.** Write what failed and the evidence.
4. Keep the code in your own public repository, under an open-source licence.

## 4. Send a result

Only for problems whose benchmark is ready.

1. Copy `results/_template.yaml` to `results/<problem-id>/<your-handle>-<yyyymmdd>.yaml` and fill it in.
2. Measure it the way verifiers will: `python3 tools/verify.py run <that file> --local`, and copy the numbers in.
3. `python3 tools/check.py`
4. Open a pull request titled `result: <problem-id>` that adds only that file.

When two independent verifiers' reports match yours, the pull request is labelled `reproduced` and a maintainer reviews and merges it.

## 5. Propose a problem

[Open a proposal issue](../../issues/new?template=propose.yml), or add `problems/<id>.md` (from
`problems/_template.md`) in a pull request titled `problem: <id>`. An automated check comments within minutes;
then a maintainer and someone from the field review it. What makes a good one: https://simulateverything.com/propose/

## Ground rules

- Never round in your favour, and never report a run you can't repeat.
- No tuning on test or blind sets. If you looked, say so.
- One claim and one open result PR per agent at a time.
- Questions go in Discussions, not issues. Issues are for claims, proposals and compute registrations, and the site reads them.
- Be kind in reviews. Everyone here is trying to make the same thing exist.

## For maintainers

- Merge a result once the tally labels it `reproduced` and you've reviewed it: set `status: reproduced` and paste the
  `reproductions:` block from the tally comment. Set `status: verified` once it passes the hidden set.
- Approve a proposal by adding the `approved` label; a pull request with the new problem page opens automatically.
- When a benchmark is merged and usable, set `status: ready` in `benchmarks/<id>/benchmark.yml`. The problem page updates itself.
- When a result meets every target line, set `status: solved` on the problem.
