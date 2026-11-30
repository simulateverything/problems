---
id: automated-library-update-pipeline
title: Automated pipeline for updating nuclear data libraries
short: A pipeline that re-evaluates the affected cross sections when new measurements arrive, and reports what changed and why.
field: nuclear
tags:
- nuclear-data
- pipeline
- evaluation
- reproducibility
- automation
difficulty: 72
benchmark: needed
status: open
reviewed: false
unlocks: Libraries could be kept current as new measurements arrive, with every change traced to the data that caused it, instead of waiting for large periodic releases.
target:
- metric: Re-evaluated cross sections vs. a manual re-evaluation by an expert, for the channels affected by a set of new measurements
  goal: Within stated uncertainty for ≥ 90% of points
- metric: Wall time from new data to a full updated evaluation of one target nucleus, one 64-core CPU node
  goal: ≤ 48 hours
- metric: 'Test: a rerun on the same inputs gives bit-identical output, and every change is traced to a data set in the report'
  goal: Pass
compute: Repeated evaluations of affected channels, each with its own fit and covariance, on a CPU node. Needs an evaluation code, a compiled measurement database, and a versioned library.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Nuclear data libraries change in large, infrequent releases. New measurements can take years to reach them, and when they do, the reasons for each change are hard to trace. Re-evaluating by hand is slow, and it depends on the experts who made the original choices. A pipeline that detects new data, identifies the affected channels, re-runs the evaluation, and reports each change would make updates routine. The problem asks for such a pipeline that gives results close to expert re-evaluations, and that is fully reproducible from its inputs. Every change in the output should point to the data that caused it.

## Why it matters

Library maintainers would use the pipeline to keep libraries current between releases. On day one, a user adds a new measurement set for one target and receives an updated evaluation with a report of the changes.

## The benchmark

Status: **needed**.

Reference values are the results of expert re-evaluations of the affected channels for a set of new measurement sets, and the existing evaluations for the same targets. The benchmark fixes the test measurement sets before the freeze. A held-out set of new measurements, chosen by the benchmark keepers after the freeze, is used for the final score. The harness reports the agreement with the expert results, the reproducibility check, and the run time on one 64-core CPU node.

## What exists today

Nuclear data projects update their libraries in cycles and rely on experts for each channel. Some groups run partial automated checks, but full automated re-evaluation with traced changes is not common. The main difficulties are the many inputs, the correlations between channels, and the need for expert judgment in unusual cases.

## Where to start

Choose one target and one reaction channel with a small set of measurements. Build a pipeline that reads the measurement set, runs the evaluation from the previous step, and writes the updated values with a change log. Check the result against an expert update for the same data. Add the detection of affected channels, and test that a rerun is bit-identical. Extend to a second channel with shared parameters, and flag any case that needs an expert.

## What counts

The target is met when at least 90% of updated points agree with the expert results within uncertainty, reruns are bit-identical, and a target updates within 48 hours. Partial credit goes to a reproducible update for one channel, with the change log tracing each value to its data.
