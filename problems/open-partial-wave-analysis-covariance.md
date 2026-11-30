---
id: open-partial-wave-analysis-covariance
title: Partial-wave analysis code with full covariance
short: An open code that fits nucleon-nucleon scattering phase shifts to data and reports the uncertainty of each fitted value.
field: nuclear
tags:
- partial-wave-analysis
- scattering
- covariance
- nucleon-nucleon
- data-analysis
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Phase-shift analyses could be reproduced and updated by anyone with new data, and their uncertainties could go straight into interaction fits.
target:
- metric: Fitted phase shifts vs. a published analysis, same data set, lab energies up to 300 MeV
  goal: Within stated uncertainty for ≥ 95% of values
- metric: Wall time for one full analysis with the covariance matrix, one laptop CPU
  goal: ≤ 10 min
- metric: 'Test: the code reproduces the χ² per data point of the published fit to three significant figures'
  goal: Pass
compute: 'Small: a fit over a few thousand data points, on a laptop CPU. Needs the public scattering database.'
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Nucleon-nucleon scattering data are the main test of nuclear forces. To use them, physicists first extract phase shifts, which describe how the scattering depends on angular momentum and energy. Extracting them is a careful fit that must include the uncertainties of every data point and the normalization of each experiment. Several published analyses exist, but their codes are often not public, and their covariance treatment is hard to reproduce. The problem asks for an open code that takes scattering data with their uncertainties and correlations, fits the phase shifts, and returns a full covariance matrix. It should reproduce a published analysis before it is used for new data.

## Why it matters

Interaction builders use phase shifts as targets for their fits, and need their uncertainties to avoid overfitting. On day one, a user runs the code on a new data set and gets phase shifts with covariance for their fit.

## The benchmark

Status: **needed**.

Reference results are the published phase shifts and χ² values from an established analysis, on the public data set they used. The benchmark fixes the data subset and energy range before the freeze. A held-out set of data, chosen by the benchmark keepers after the freeze, is used to test the covariance. The harness reports agreement with the published values, the χ² per point, and the run time on one laptop CPU.

## What exists today

Several established phase-shift analyses exist, and they reproduce the scattering data well up to moderate energies. Their codes are mostly private, and the treatment of normalization and correlated errors is described in papers rather than in code. Open tools exist for parts of the workflow, but a complete open analysis with covariance is not widely available. Reproducing the published uncertainties is often the hardest step.

## Where to start

Obtain the public scattering data and the published phase shifts from one analysis for the lowest partial waves. Write a fit that reproduces the central values first, then add the normalization factors for each experiment. Compute the covariance from the Hessian at the minimum, and compare the uncertainties with the published ones. Extend to all partial waves up to 300 MeV, and document each assumption. Keep the code small and readable so other groups can check it.

## What counts

The target is met when at least 95% of fitted phase shifts agree with the published values within their uncertainties, the χ² per point matches to three figures, and the analysis runs within ten minutes. Partial credit goes to correct results for the lowest partial waves, with the covariance documented.
