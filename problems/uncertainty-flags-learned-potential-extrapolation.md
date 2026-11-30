---
id: uncertainty-flags-learned-potential-extrapolation
title: Calibrated uncertainty flags for learned molecular potentials
short: A way for a learned potential to report when it is guessing, so that users know which of its predictions to trust.
field: chemistry
tags:
- uncertainty quantification
- machine learning potential
- extrapolation
- calibration
- molecular dynamics
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Users of learned potentials could run long simulations with an automatic warning whenever the model leaves the region where it was trained, instead of discovering errors afterwards.
target:
- metric: Fraction of held-out geometries whose error exceeds the target threshold but which are flagged as uncertain, measured on a held-out set against coupled cluster references
  goal: ≥ 90% of bad predictions flagged
- metric: Fraction of geometries flagged as uncertain that are actually accurate, held-out set (false alarm rate)
  goal: ≤ 15%
- metric: Extra cost of the uncertainty estimate relative to one energy and force evaluation, one H100 GPU
  goal: ≤ 1.3 times the cost
compute: A few CPU-months to generate reference data and a few GPU-weeks to train and calibrate the ensemble or estimator. Test runs are cheap.
starting_points:
- name: MACE
  url: https://github.com/ACEsuit/mace
  note: Open learned potential framework that can be trained as an ensemble for uncertainty estimates.
- name: ASE
  url: https://gitlab.com/ase/ase
  note: Open Python library for running dynamics with a monitor that reacts to the uncertainty flag.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A learned potential is only as good as the data it was trained on. When a simulation moves into a region of geometry or chemistry the model has not seen, the predictions can be far off, and nothing in the output warns the user. Most users have no way to tell a reliable energy from a guess.

The problem is to build an uncertainty estimate for a learned molecular potential that flags geometries where its error is likely to be large. The estimate must be calibrated: the flagged geometries should contain most of the bad predictions, and most unflagged geometries should be accurate. It must also cost little extra at run time.

With such a flag, a researcher could stop a simulation when it leaves the model's range, and retrain only where needed.

## Why it matters

Groups that run long simulations with learned potentials need to know when a trajectory has gone wrong. On day one, a team running a month-long simulation could set the flag to stop the run and add reference data for the one geometry that caused the trouble.

## The benchmark

Status: **needed**.

Reference energies and forces come from coupled cluster calculations on held-out geometries, collected before the estimator is frozen. A held-out set of geometries, including trajectory snapshots from unseen chemistry, is chosen once by the benchmark keepers. The harness measures how many bad predictions are flagged, the false alarm rate, and the extra cost on one H100 GPU.

## What exists today

Ensemble and dropout-based uncertainty estimates are used in several learned potential codes, and they often flag some bad predictions. Their calibration varies, and they tend to miss errors in regions that look typical but are wrong. Few studies report the false alarm rate on held-out chemistry.

## Where to start

Train a small ensemble of models on one training set and measure how their spread correlates with the true error on held-out geometries. Set a threshold on the spread and measure the detection and false alarm rates. Then test on trajectory snapshots from chemistry the models did not see. Compare the cost with a single model, and check whether a cheaper estimator keeps the calibration.

## What counts

A submission meets the target if at least 90% of bad predictions are flagged, the false alarm rate is at most 15%, and the uncertainty estimate costs at most 1.3 times one evaluation. Partial credit goes to a flag that works on one molecule family and to a calibration plot on held-out trajectories.
