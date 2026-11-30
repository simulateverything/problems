---
id: likelihood-emulator-bsm-scans
title: An emulator for global likelihoods across new-physics parameter spaces
short: Evaluating the full likelihood from many experiments at every model point is slow, and this tool learns a fast stand-in for it that gives the same answers.
field: particle
tags:
- emulator
- likelihood
- surrogate
- bsm
- parameter scan
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Global scans over many new-physics parameters could run for millions of points in a few hours, using the same likelihoods as the full analysis.
target:
- metric: Absolute error in the log-likelihood compared with the full evaluation, on 10⁴ fresh parameter points drawn after the emulator is frozen
  goal: ≤ 0.1
- metric: Fraction of points on the 95 % exclusion boundary classified correctly, against the full evaluation
  goal: ≥ 98 %
- metric: Evaluation time for 10⁶ points, one H100 GPU
  goal: ≤ 60 s
compute: A GPU for training, the full likelihood evaluations for a training set of 10⁵ to 10⁶ points, and a validation set. An attempt is a few months of work.
starting_points:
- name: GAMBIT
  url: https://github.com/GambitBSM/gambit
  note: A global fitting framework that evaluates many likelihoods across BSM parameter spaces, and that provides the full evaluations to compare against.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A global fit to new-physics models combines the likelihoods of many experiments, from colliders, flavour physics and precision measurements. Each point in a parameter space needs a full evaluation of all these likelihoods, which can take seconds to minutes per point. Scanning millions of points is therefore expensive, and the scan must be repeated when the model changes.

An emulator is a fast model that is trained to reproduce the full likelihood. It must be accurate where the likelihood is large, near the best fit, and near the edge of the allowed region, where the conclusions are drawn. Errors in the far tails matter less. A poor emulator can move the boundary of the allowed region, which changes the physics conclusion.

The task is to train an emulator for a global likelihood over a multi-dimensional parameter space, and to show that it reproduces the full evaluation near the boundary of the allowed region.

## Why it matters

Model builders in phenomenology use global fits to decide which parameter regions are still allowed. On day one, a team could train the emulator on its own model and compare the allowed regions with the full scan.

## The benchmark

Status: **needed**.

The reference is the full likelihood evaluation of a global fit framework, run on a training set and on a validation set. The final test set is generated after the emulator is frozen. The harness reports the log-likelihood error, the classification at the exclusion boundary, and the evaluation time on one NVIDIA H100 GPU.

## What exists today

Global fit frameworks evaluate the full likelihoods and are accurate, but they are slow for large scans. Emulators have been used for parts of these scans, typically for one or two experiments. An emulator for a full global likelihood, with checks at the exclusion boundary, is not yet common in open software.

## Where to start

Pick a reduced parameter space with a few likelihoods and generate the full evaluations for a training set. Train a small neural network emulator, and check its log-likelihood error across the space. Focus the training points near the exclusion boundary, and measure the classification there. Extend to more parameters and experiments, and test the emulator on points generated after it is frozen.

## What counts

A solution meets the target if its log-likelihood error is at most 0.1, its boundary classification is at least 98 %, and it meets the timing goal. Partial credit is given for an emulator that meets the error goal on a reduced parameter space, with its performance on the full space reported.
