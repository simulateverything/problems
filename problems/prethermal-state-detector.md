---
id: prethermal-state-detector
title: A detector for prethermal states in long quench simulations
short: A method that tells when a simulated quantum system has settled into a long-lived intermediate state, and when it has not.
field: quantum-matter
tags:
- prethermalization
- quench
- thermalization
- diagnostics
- many-body
difficulty: 65
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could tell real long-lived states from artefacts of short simulations, and know how long a run must be.
target:
- metric: Correct classification of prethermal vs thermal behaviour, held-out quench runs on exact 20-site clusters
  goal: ≥ 95 % agreement with exact labels
- metric: Estimated plateau time vs exact long-time evolution, 20-site cluster, relative error
  goal: ≤ 15 %
- metric: Run time for the detector on a set of 100 trajectories, one 64-core CPU node
  goal: ≤ 1 h
compute: Time series of local observables from many runs, and a statistical test on them. The detector itself is cheap, but its training data need exact cluster runs.
starting_points:
- name: QuTiP
  url: https://qutip.org
  note: Tools for time evolution of small quantum systems, useful for generating exact labelled runs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A quench can leave a quantum system in a state that looks settled for a long time, then slowly changes. This prethermal behaviour is important in many driven experiments. It is also easy to mistake for true equilibrium, or to miss altogether if the simulation is too short.

The task is a detector that reads a time series of observables from a simulated quench and says whether the system is in a prethermal state, has thermalised, or has not yet settled. It should estimate how long the plateau lasts, with an uncertainty.

The detector must be checked on runs where the exact answer is known, and must say when the data do not contain enough time to decide.

## Why it matters

Those who run long quench simulations need to know whether a plateau is real before they report it. A detector would give a consistent standard, and would flag runs that are too short to support a claim.

## The benchmark

Status: **needed**.

Reference data come from exact time evolution of 20-site clusters, which show prethermal or thermal behaviour, with labels fixed by long exact runs. The benchmark uses quench settings chosen after the detector is frozen, and a separate set of clusters kept back for the final check. The harness reports the classification agreement, the plateau-time error, and the run time for 100 trajectories.

## What exists today

Thermalisation is usually judged by eye or by comparing a few observables with a thermal ensemble. Statistical tests on time series exist, but they are not tuned to prethermal plateaus, and their false-alarm rates are seldom reported. No accepted, benchmarked detector exists for this purpose.

## Where to start

- Generate exact 16-site quench runs and label them by eye, then check how simple observables behave.
- Fit a plateau model to the time series, and estimate its end with an uncertainty.
- Train a classifier on features from the time series, and test on held-out clusters.
- Extend to 20 sites, and report where the detector declines to decide.

## What counts

Meeting the classification and plateau targets on the held-out clusters earns full credit. A detector that gives correct labels on 16-site runs, with honest abstentions, earns partial credit.
