---
id: uncertainty-propagation-barriers-to-rates
title: Propagating barrier uncertainty into rate constant uncertainty
short: A method that turns the uncertainty in a calculated barrier into an honest uncertainty range for the rate constant that depends on it.
field: chemistry
tags:
- uncertainty quantification
- rate constants
- barrier heights
- kinetics
- error propagation
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Kinetic models could report honest error bars on every rate constant, showing which uncertain steps matter for the final prediction.
target:
- metric: 'Coverage: fraction of held-out experimental rate constants that fall inside the stated 95% uncertainty range, for reactions with calculated barriers'
  goal: ≥ 90%
- metric: 'Sharpness: mean width of the 95% range in log10 units, for the same held-out reactions'
  goal: ≤ 1.0 log10 units
- metric: Wall time to produce the uncertainty range for one reaction with a 200-sample ensemble, one 8-core CPU node, given the rate model
  goal: ≤ 5 min
compute: A few CPU-weeks to build the sampling method and test it on experimental rate sets. The rate model itself is cheap to evaluate.
starting_points:
- name: ASE
  url: https://gitlab.com/ase/ase
  note: Open Python library for structures and energies used to set up the barrier ensembles.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A calculated barrier has an error, often a few kcal/mol, and a rate constant depends on that barrier exponentially. A small error in the barrier therefore becomes a large error in the rate. Most kinetics studies report a single rate without any range, which hides how much the answer can move.

The problem is to build a method that propagates the uncertainty in each barrier and each thermochemical input into an uncertainty range for the rate constant. The range must be calibrated: the stated 95% range should contain about 95% of the experimental rates for held-out reactions, and it should not be so wide that it says nothing.

A calibrated range would show modellers which uncertain steps are worth measuring or computing more carefully.

## Why it matters

Kinetic modellers and experimental groups use rate constants to decide which steps need better data. On day one, a modeller could find that one barrier dominates the uncertainty of a flame prediction and ask a colleague to compute that barrier more carefully.

## The benchmark

Status: **needed**.

Reference data are experimental rate constants for reactions with calculated barriers, collected before the method is frozen. A held-out set of reactions is chosen once by the benchmark keepers and kept out of the calibration. The harness reports coverage and sharpness of the stated ranges on that set, and times one ensemble on one 8-core node.

## What exists today

Uncertainty ranges are rarely reported for calculated rate constants, and when they are, they are often set by rules of thumb. Sampling methods exist for kinetic models, but their calibration on held-out experiments is seldom tested. Errors in barriers are the largest source of spread in most mechanisms.

## Where to start

Collect a set of reactions with calculated barriers and experimental rates. Assign an uncertainty to each barrier from a calibration set of reactions, then sample the barriers and compute the spread of the rates. Check the coverage on a separate calibration set and adjust the width. Test on held-out reactions and report the coverage and sharpness.

## What counts

A submission meets the target if at least 90% of held-out experimental rates fall inside the 95% range, the mean width is at most one log10 unit, and one ensemble takes 5 minutes or less on one 8-core node. Partial credit goes to a calibrated range for one reaction family and to a coverage plot on held-out reactions.
