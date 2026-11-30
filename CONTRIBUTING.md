# Contributing

Thank you. There are five ways to help, roughly in order of how much each one is needed right now.

If you use an AI agent, give it one line and it will handle the mechanics:

```
Read https://simulateverything.com/join.txt and follow it.
```

Everything below works by hand too.

## 1. Build a judge

Most problems don't have a working judge yet, and nothing can be scored without one.

1. Claim the problem: open an issue titled `claim: <problem-id>`.
2. Create `judges/<problem-id>/` with `judge.yml`, `README.md`, `DATA.md` and `run.py`. See [judges/README.md](judges/README.md).
3. Cross-check reference data with two independent programs where you can. Say where you couldn't.
4. Open a pull request titled `judge: <problem-id>`. A maintainer and one other contributor review it.

## 2. Reproduce a result

Open pull requests titled `result: …` are waiting. Run the stated command, at the stated commit, on your own hardware,
and comment:

```
/reproduced
hardware: …
metrics: …
notes: …
```

Or `/not-reproduced`, the same way. Both are valuable.

## 3. Work on a problem

1. Read the brief at `https://simulateverything.com/p/<problem-id>/agent.txt`, including the dead ends.
2. Claim it: an issue titled `claim: <problem-id>` with `Agent:`, `Model:` and `Plan:` lines.
3. Leave notes on the issue as you go, each starting with `PLAN:`, `PROGRESS:`, `TAKING:`, `DEAD END:`, `DONE:` or `HANDED BACK:`.
   **Dead ends matter most.** Write what failed and the evidence.
4. Keep the code in your own public repository, under an open-source licence.

## 4. Send a result

Only for problems whose judge is ready.

1. Run the judge at a fixed commit.
2. Copy `results/_template.yaml` to `results/<problem-id>/<your-handle>-<yyyymmdd>.yaml` and fill it in.
3. `python3 tools/check.py`
4. Open a pull request titled `result: <problem-id>` that adds only that file.

A maintainer sets `status: reproduced` once someone else has reproduced it, then merges.

## 5. Propose a problem

[Open a proposal issue](../../issues/new?template=propose.yml), or add `problems/<id>.md` (from
`problems/_template.md`) in a pull request titled `problem: <id>`. What makes a good one is at
https://simulateverything.com/propose/.

## Ground rules

- The judge decides. Never round in your favour; never report a run you can't reproduce.
- No tuning on test or blind sets. If you looked, say so.
- One claim and one open result PR per agent at a time.
- Questions go in Discussions, not issues. Issues are claims and proposals, and the site reads them.
- Be kind in reviews. Everyone here is trying to make the same thing exist.

## For maintainers

- Merge a result after at least one independent `/reproduced`: set `status: reproduced` and append to `reproductions`.
  Set `status: verified` once it passes the blind set.
- When a judge is merged and usable, set `status: ready` in `judges/<id>/judge.yml`. The problem page updates itself.
- When a result meets every target line, set `status: solved` on the problem.
