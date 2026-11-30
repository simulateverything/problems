---
id: nucleon-correlator-signal-control
title: Noise-controlled nucleon correlators at long Euclidean times
short: A method that keeps the signal of proton and neutron correlators from being lost in noise at the late times needed for accurate results.
field: particle
tags:
- lattice-qcd
- nucleon
- signal-to-noise
- correlators
- statistics
difficulty: 65
benchmark: needed
status: open
reviewed: false
unlocks: Nucleon matrix elements, such as the proton spin and charge content, could be measured with errors that shrink with the available compute.
target:
- metric: Statistical error on the nucleon axial charge at the target time, against an exact high-statistics reference on the same configurations, one 8-GPU node
  goal: ≤ 1% at equal cost
- metric: Bias of the extracted ground-state matrix element against the reference at the same time separation
  goal: ≤ 0.5σ
- metric: Cost per configuration for the full correlator set on one H100 GPU
  goal: ≤ 1× standard method
compute: Requires several thousand configurations on a fine lattice with light quarks. Measurement cost dominates; generation is reused.
starting_points:
- name: QUDA
  url: https://github.com/lattice/quda
  note: Solver library used for the quark propagators in nucleon measurements.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The proton and neutron are the building blocks of ordinary matter. Lattice QCD computes their properties, such as the axial charge that governs neutron decay, by measuring correlation functions over time. The signal decays exponentially with the time separation, while the noise from the quark propagators grows, so accurate results need a time window that the raw data cannot support at reasonable cost.

The standard approach uses a fixed set of source positions and time separations, which leads to large errors on the ratio of correlators at the largest times. Several proposed techniques reduce this noise, but they have been tested mainly on a few ensembles, and their gains are not always stable across quark masses.

The ask is a method that reduces the statistical error on the nucleon axial charge at a fixed compute budget, and that passes a bias test against a high-statistics reference. It must work on realistic ensembles, not only on toy data.

## Why it matters

Nucleon matrix elements feed into neutron decay analyses, dark matter searches, and the spin structure of the proton. A method that cuts errors at fixed cost would make these quantities useful for experimental comparisons sooner.

## The benchmark

Status: **needed**.

The reference is a high-statistics measurement on a set of public fine-lattice ensembles, with light quarks and a standard action. The held-out data are configurations from a separate ensemble generated after the method is frozen. The harness compares the statistical error and bias of the nucleon axial charge at several time separations, with the cost of all measurements counted. Reference hardware is one 8-GPU node.

## What exists today

Standard nucleon measurements use multiple source positions and the ratio method, and they reach percent-level errors on the axial charge with large compute. Noise reduction using truncated solver and multi-level methods is used in several groups, and it helps. Gains depend strongly on quark mass and lattice size. No method has yet been shown to hold its gain across the full range of public ensembles without tuning.

## Where to start

Start from the standard ratio method on one ensemble, and measure the error at several time separations to set the baseline. Add a multi-level or truncated-solver scheme and check that the bias stays zero. Use the same total cost for each comparison. Then test on a second ensemble with a different quark mass, and report where the gain disappears.

## What counts

The method meets the target when it reduces the statistical error at equal cost, with bias inside the stated limit, on the held-out ensemble. Partial credit goes to a correct method with a gain on the training ensemble and to a measurement plan that matches the standard result at lower cost.
