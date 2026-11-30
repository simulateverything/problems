---
id: sign-problem-severity-classifier
title: A tool that rates how severe a model's sign problem is
short: A fast tool that reads a lattice model and estimates how hard its sign problem will be for quantum Monte Carlo, before a long run is started.
field: quantum-matter
tags:
- sign-problem
- quantum-monte-carlo
- diagnostics
- lattice-models
- estimation
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could decide which models are worth a long Monte Carlo run, and which need a different method, before spending any compute.
target:
- metric: Agreement with the measured average sign on a held-out set of 50 small models, correct rank order of severity (Spearman correlation)
  goal: ≥ 0.8
- metric: Wall time per model for the estimate, one 8-core CPU node
  goal: ≤ 10 s
- metric: Fraction of sign-free models in the held-out set that the tool labels as sign-free
  goal: ≥ 95%
- metric: Licence
  goal: OSI-approved, builds from source
compute: Seconds per model on a laptop CPU. The reference signs need short exact or Monte Carlo runs on small lattices.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The sign problem is the main reason many electron models cannot be solved by quantum Monte Carlo. When the sampled weights take both signs, the noise grows exponentially with the size of the system and the inverse temperature. Researchers often find this only after a long run has failed.

A quick estimate of how severe the sign problem is would save a great deal of time. Rules that look at the symmetry or the form of the Hamiltonian catch some cases but miss others, and the right answer depends on the details.

The task is to build a tool that takes a lattice model and returns a severity rating. The rating should rank models in the same order as the measured average sign on small systems, and it should label sign-free models correctly.

## Why it matters

Physicists choosing a method for a new electron model would use it on day one to decide whether Monte Carlo is viable, so that they can pick another method early if it is not.

## The benchmark

Status: **needed**.

The reference is the average sign measured in short Monte Carlo or exact runs on 50 small held-out models, chosen by the benchmark keepers after the tool is frozen. Sign-free models are identified by an exact check of the sign structure. Reference hardware is one 8-core CPU node. The harness reports the rank correlation, the sign-free accuracy and the time per model.

## What exists today

The average sign is measured directly in Monte Carlo codes, but this needs a run. Symmetry-based rules identify some sign-free models, and they are used in practice. A general-purpose severity estimate that works across model families has not been established.

## Where to start

Collect a set of small models with known average signs from short runs. Compute simple features, such as the form of the hopping and the presence of frustrating bonds. Fit a simple, interpretable score and check the rank correlation with cross-validation. Then add a check for sign-free structure, and test on the held-out models.

## What counts

Meets the target if the rank correlation, sign-free accuracy and time lines hold on the held-out set. Partial credit goes to a score that ranks the training models correctly and to a correct sign-free check on a set of known cases.
