---
id: sign-free-basis-search-tool
title: A search tool for sign-free basis changes
short: A tool that searches for a change of basis that removes the fermion sign problem, so that Monte Carlo runs are cheap and exact.
field: quantum-matter
tags:
- sign-problem
- basis-change
- sign-free
- quantum-monte-carlo
- search
difficulty: 80
benchmark: needed
status: open
reviewed: false
unlocks: Some models that are out of reach for Monte Carlo could become routine, if a basis that removes their sign problem can be found automatically.
target:
- metric: Fraction of a held-out set of 30 models where the tool finds a basis with an average sign of 1 within numerical precision, when such a basis is known to exist
  goal: ≥ 50%
- metric: Average sign of the best basis found on the remaining models, against the value from the reference search, absolute difference
  goal: ≤ 0.02
- metric: Wall time per model for the search, one 64-core CPU node
  goal: ≤ 12 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: Hours to a day per model on a CPU node. The search is the expensive part.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Some models have a sign problem in one basis and none in another. If a change of basis, such as a local rotation of orbitals or spins, makes all Monte Carlo weights positive, the model becomes cheap to simulate. Finding such a basis is one of the few general routes around the sign problem.

The search space is large, and most bases do not help. Known sign-free bases were usually found by hand, using insight into a particular model. A search tool that works on new models would be a real step forward, but it can be fooled by local minima and by bases that look good on small systems only.

The task is to write a tool that searches over local basis changes and reports a basis with the best average sign. It must find sign-free bases for held-out models where one is known to exist, and match the reference search on the rest.

## Why it matters

Physicists studying new electron or spin models would use it on day one to test whether a sign-free route exists, which decides whether a long Monte Carlo project is worth starting.

## The benchmark

Status: **needed**.

Models with known sign-free bases come from the published literature and from exact checks, and they are used as the positive set. The reference search results on the other models come from an exhaustive or long search on small systems. The benchmark keepers choose 30 held-out models after the tool is frozen. Reference hardware is one 64-core CPU node. The harness reports how many sign-free bases are found, the average sign error and the run time.

## What exists today

Sign-free bases have been found by hand for several model families. Automated searches over local bases exist in research work, but they are slow and do not work across most models. There is no open general search with a documented success rate on held-out models.

## Where to start

Start from a model with a known sign-free basis, and check that your search finds it. Restrict the search to a small set of local rotations to keep it manageable. Add a score based on the average sign on a small system, then test whether it generalises to larger sizes. Run the search on the held-out set and record the successes and failures.

## What counts

Meets the target if the success fraction, average sign error and time lines hold on the held-out models. Partial credit goes to recovering known sign-free bases on a set of published models and to a search that improves the average sign on at least half of the other models.
