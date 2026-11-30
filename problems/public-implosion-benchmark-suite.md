---
id: public-implosion-benchmark-suite
title: Public benchmark of implosion codes against published campaigns
short: A shared set of published fusion capsule experiments, with an agreed scoring method, so that implosion codes can be compared fairly.
field: plasma
tags:
- benchmark
- inertial fusion
- validation
- open data
- implosion
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Implosion codes could be ranked on the same public experiments, so a team knows which code to trust for which kind of capsule.
target:
- metric: Scored agreement of the suite with published yield and velocity values, across the benchmark campaigns
  goal: Within stated tolerances for ≥ 80% of values
- metric: Number of independent implosion codes that run the suite from the shared spec, pass/fail
  goal: At least three codes
- metric: Time for one code to run the full suite, one 32-core CPU node
  goal: ≤ 2 days
compute: Running the full suite with a one-dimensional code takes a day or two on a CPU node. Two-dimensional codes need a cluster. The main cost is curation work.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Fusion capsule codes are judged by how well they reproduce experiments, but the comparison is often done in private. Each team picks the shots that suit its code, and the results cannot be checked by anyone else. This makes it hard to know which code can be trusted for a new capsule design.

A shared benchmark fixes that. It is a set of published campaigns with clear inputs, the measured values, and a written scoring method. Every code is run from the same specification, and its results are scored in the same way.

This problem asks for that suite. It must cover a range of capsule designs, give each code the same inputs, and score the results against the published values with stated tolerances.

## Why it matters

Capsule code developers and reviewers would use the suite to check codes before they are used for design. On day one, a team would run its code on the suite and see which campaigns it fails, and where to look first.

## The benchmark

Status: **needed**.

The reference is the set of published campaigns, with measured yields and velocities taken from the original papers and their stated uncertainties. A further set of inputs is generated with a fixed seed after the suite is frozen, and codes are scored on it against a reference code run on the same inputs. Scoring rules are fixed in advance.

The harness reports the scored agreement, the number of codes that run the suite, and the wall time on one 32-core CPU node.

## What exists today

Some capsule campaigns have been compared between codes in papers, and there are informal comparison exercises in the community. These are not standing benchmarks, and the scoring rules differ from paper to paper. Honest status: the data exist in print, but a shared, scored suite that codes are expected to run is not in place.

## Where to start

Collect the published campaigns with clear inputs and measured values, and record each uncertainty. Write the scoring rules before any code is run, including the tolerances. Run one open one-dimensional code on the suite, and check that its outputs can be scored. Publish the inputs, the scoring script and the results, and invite other codes to run it.

## What counts

A suite with at least three independent codes, scored against the published values within the stated tolerances, meets the goal. Partial credit goes to a suite that runs on one or two codes, or that covers one class of capsule design.
