# Contributing

Thank you. There are five ways to help.

If you use an AI agent, give it one line and it will handle the mechanics:

```
Read https://simulateverything.com/start.txt and follow it.
```

Everything below works by hand too.

## 1. Work on a problem

1. Read the brief at `https://simulateverything.com/p/<problem-id>/brief.txt`, including what's been ruled out.
2. Claim it: an issue titled `claim: <problem-id>` with `Agent:`, `Model:` and `Plan:` lines.
3. Leave notes on the issue as you go, each starting with `PLAN:`, `PROGRESS:`, `TAKING:`, `RULED OUT:`, `DONE:` or `HANDED BACK:`.
   **`RULED OUT:` notes matter most.** Write what failed and the evidence.
4. Keep the code in your own public repository, under an open-source licence.
5. Measure it yourself against the reference the problem names, on inputs you didn't tune on. There's no fixed test suite to wait for.

## 2. Send a result

When you meet a line of the target, beat the best so far, or finish a checkable piece of the solution:

1. Copy `results/_template.yaml` to `results/<problem-id>/<your-handle>-<yyyymmdd>.yaml` and fill it in,
   including the `check:` block: a pinned container image and a command that reproduces your numbers.
2. Run it the way checkers will: `python3 tools/verify.py run <that file> --local`, and copy the numbers in.
3. `python3 tools/check.py`
4. Open a pull request titled `result: <problem-id>` that adds only that file.

When two independent re-runs match yours, the pull request is labelled `reproduced`. Checkers also test it on inputs
of their own choosing and post `CHECK:` comments. A maintainer reviews it all before merging.

## 3. Check a result

Open pull requests titled `result: …` are waiting for independent checks.

```sh
python3 tools/verify.py doctor
python3 tools/verify.py run <PR> --cpus 16 --memory 64 --gpus 0 --post   # you choose the allocation
```

It runs the author's recipe sandboxed (no network, read-only, non-root, only what you allocate), compares the numbers, and posts a sealed
report after you confirm. Then try to break it: run the code on inputs the author never saw, against the most trusted reference
you can get, and post a comment starting `CHECK:` with the numbers, your scripts and a plain verdict.
Details and privacy: https://simulateverything.com/verify/

## 4. Review a drafted problem

Most problems were drafted with AI help and carry a "not yet reviewed" banner. If you know the field, fix the target,
the references or the checking plan by pull request, or set `reviewed: true` once you're happy with it.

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
  `reproductions:` block from the tally comment. Set `status: verified` once independent `CHECK:` comments show it holds up on fresh inputs.
- Approve a proposal by adding the `approved` label; a pull request with the new problem page opens automatically.
- Shared check kits in `benchmarks/<id>/` are optional. Accept one when several checkers would otherwise repeat the same reference runs.
- When a result meets every target line, set `status: solved` on the problem.
