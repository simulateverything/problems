---
id: shared-validation-benchmark-public-shots
title: Shared validation benchmark built from public tokamak shot data
short: A common, public set of tokamak discharges with agreed measurements and scoring rules, so that plasma models can be compared with experiment fairly.
field: plasma
tags:
- validation
- benchmark
- tokamak
- open data
- experiment
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Plasma codes could be ranked against the same measured discharges, so claims of agreement with experiment can be checked by anyone.
target:
- metric: Scored agreement of models with measured quantities across benchmark discharges, with stated measurement errors
  goal: Within tolerance for ≥ 80% of values
- metric: Number of independent plasma codes that run the benchmark from the shared spec, pass/fail
  goal: At least three codes
- metric: Time for one code to run the full benchmark, one 32-core CPU node
  goal: ≤ 2 days
compute: Running the benchmark with one transport code takes a day or two on a CPU node. The work is mostly in curating the data and the scoring rules.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Plasma models are often compared with experiment in private. Each group picks the discharges that suit its model, uses its own data handling, and reports its own score. Outsiders cannot check the comparison, and two codes that both claim agreement may have been tested on different shots.

A shared benchmark fixes this. It is a set of public discharges, each with its measured values, their stated errors, and the inputs the models need. It also includes a written scoring method that is fixed before any code is run.

This problem asks for that benchmark. It must cover a range of discharges and quantities, provide every input a model needs, and score results against the measurements with stated tolerances.

## Why it matters

Code developers, reviewers and experiment teams would use the benchmark to test models before they are trusted. On day one, a team would run its code on the benchmark and see which quantities and discharges it fails, and where to look first.

## The benchmark

Status: **needed**.

The reference is the set of public discharges, with measured profiles and scalars taken from published or released data and their stated uncertainties. A further hidden set of discharges, kept by the benchmark keepers, is scored only by them, so codes cannot be tuned on it. Scoring rules are fixed before the first run.

The harness reports the scored agreement, the number of codes that run the suite, and the wall time on one 32-core CPU node.

## What exists today

Shared comparisons have been run for specific models and devices, and some public shot databases exist. Scoring rules and the choice of discharges vary between studies, which makes results hard to compare. Honest status: public data and comparison exercises exist, but a standing, scored benchmark that several plasma codes are expected to run is not in place.

## Where to start

Choose a set of public discharges with complete input data and measured profiles, and record each measurement's error. Write the scoring rules and the tolerances before running any code. Run one open transport code on the set and check that its outputs can be scored. Publish the inputs, the scoring script and the results, then invite other codes to run the benchmark.

## What counts

A benchmark with at least three independent codes, scored against the measured values within the stated tolerances, meets the goal. Partial credit goes to a benchmark run by one or two codes, or one that covers a single device.
