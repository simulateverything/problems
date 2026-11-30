---
id: self-consistent-field-convergence-predictor
title: Predictor for slow convergence in electronic structure runs
short: A model that predicts, before a run starts, whether the electron calculation for a crystal will converge slowly, and suggests settings that fix it.
field: materials
tags:
- density-functional-theory
- convergence
- machine-learning
- electronic-structure
- workflow
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: High-throughput screens would waste far fewer cluster hours on runs that stall, because stuck cases would be fixed or flagged before they start.
target:
- metric: Fraction of held-out crystals where the predicted settings converge within the usual iteration limit
  goal: ≥ 95 %
- metric: Total energy of converged runs against the reference calculation with hand-chosen settings
  goal: Difference ≤ 1 meV per atom
- metric: Time to make a prediction for one crystal, one laptop CPU
  goal: ≤ 1 second
compute: Training needs a few thousand reference calculations, which is a cluster-week at most. A trained predictor then runs on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Self-consistent field calculations repeat until the electron density stops changing. For some crystals, especially metals with many nearly flat bands or magnetic systems, the repeats oscillate or stall. The run then uses the full cluster allocation without giving an answer, and an expert has to choose new mixing settings.

Some failures can be predicted from the structure, the electron count and the element types. A model trained on past runs could flag likely failures and suggest settings, such as smearing width or mixing weight, that usually fix them.

The ask is a predictor that reads a crystal's input and returns a risk score and recommended settings. It must be tested on held-out crystals and must not change the energy of runs that converge.

## Why it matters

Groups that run high-throughput electronic structure screens would use it on day one. They would check their input list before submitting, fix or drop the cases the predictor flags, and recover cluster time.

## The benchmark

Status: **needed**.

Reference data are the outcomes of past calculations on crystals from a public database, with their settings and iteration counts recorded. The benchmark keepers hold back a held-out set of crystals with their reference energies, which is not released. The harness reports the convergence fraction on the held-out set, the energy difference from the reference, and the prediction time on one laptop CPU.

## What exists today

Plane-wave codes include standard mixing and smearing options, and experienced users adjust them by hand. Some workflow managers retry failed runs with new settings, which wastes time on the failures. Published work on learned convergence prediction is limited, and few tools are open and tested on held-out crystals.

## Where to start

Collect past run outcomes from an open database, with inputs and iteration counts. Train a simple classifier on structure and electron count features to predict slow convergence. Test on a held-out set, and check that the recommended settings do not change the energy of runs that converge. Add the recommendation step last, and test it on the cases the classifier flags.

## What counts

Meeting the target needs the convergence fraction, the energy agreement and the prediction time together. Partial results are a classifier that flags slow runs on the held-out set, and a set of settings that fixes them for one class of crystals.
