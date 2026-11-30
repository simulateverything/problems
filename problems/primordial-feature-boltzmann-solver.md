---
id: primordial-feature-boltzmann-solver
title: Boltzmann solver for oscillating primordial power spectra
short: A way to predict CMB and structure signals from early-universe models with wiggles in their starting power, fast and accurately enough to test them against data.
field: cosmology
tags:
- primordial
- inflation
- boltzmann
- cmb
- features
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Searches for leftover signals of the early universe, such as sharp features in the starting spectrum, could test many inflation models with the same data instead of one at a time.
target:
- metric: Max relative difference in C_ℓ^TT for ℓ ≤ 2500 against a full-accuracy CLASS run with a modified primordial spectrum, over 200 test models with oscillations of varied frequency
  goal: ≤ 0.1%
- metric: Wall time per model for a five-parameter feature family, as a fraction of the full-accuracy reference, one 64-core CPU node
  goal: ≤ 0.2
- metric: Max relative difference in C_ℓ^TT for the highest feature frequencies in the test set, against the same reference
  goal: ≤ 0.2%
compute: CPU work with CLASS as the reference. Weeks to months of engineering. A GPU is optional.
starting_points:
- name: CLASS
  url: https://github.com/lesgourg/class_public
  note: Accepts a user-defined primordial spectrum and serves as the reference.
- name: CAMB
  url: https://github.com/cmbant/CAMB
  note: A second reference for primordial inputs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In the simplest models of the early universe, the starting pattern of density ripples is a smooth power law. Some models predict small, sharp wiggles in this pattern, caused by a brief change in the rate of expansion. The wiggles leave imprints in the CMB and in the distribution of galaxies, and a careful search could find them.

Testing such a model needs a Boltzmann solver run for each choice of wiggle frequency, amplitude and phase. Solvers usually sample the starting spectrum on a grid that is too coarse for the fastest wiggles, and the resulting errors can look like real signals.

The problem asks for a solver that takes an oscillating starting spectrum, samples it correctly across the full range of wiggle frequencies, and gives the CMB spectrum to the accuracy of a full run. It must handle shapes the authors did not train on.

## Why it matters

Cosmologists testing early-universe models against CMB and survey data would use it on day one. Inflation model builders would use it to check which feature shapes are still allowed, without writing custom solver code for each one.

## The benchmark

Status: **needed**.

Reference answers are full CLASS runs with a modified primordial spectrum, at settings tight enough to resolve the wiggles. Test models are drawn across feature frequency, amplitude and phase before freezing. A held-out set of wiggle shapes is chosen by the benchmark keepers after freezing, including the highest frequencies. The harness compares C_ℓ^TT with the reference for ℓ ≤ 2500, and times each model on one 64-core CPU node.

## What exists today

CLASS and CAMB accept a tabulated primordial power spectrum, but sampling it correctly for fast oscillations is left to the user. Several research codes implement specific feature models. These work for the shapes they were built for, but a general solver that covers arbitrary oscillating spectra with a checked error is not a standard tool.

## Where to start

Start by building a reference grid for the primordial spectrum that resolves the highest feature frequency of interest, and measure how the CLASS output changes with grid density. Then interpolate in log k with a sampling rule tied to the local oscillation period. Test on a sine-modulated power law first, then on shapes with a sharp step. Report an error estimate from grid refinement with every output.

## What counts

Meets the target if all three lines pass on the held-out shapes. Partial credit for correct output at feature frequencies below the tested maximum, though not the highest, or for accuracy shown on one shape family only.
