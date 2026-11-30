---
id: non-lte-line-formation-solver
title: Non-LTE line formation solver for many-line stellar spectra
short: A method that accounts for atoms being out of thermal balance, so that abundances read from stellar spectra are correct.
field: astrophysics
tags:
- non-lte
- line-formation
- stellar-abundances
- radiative-transfer
- atomic-physics
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: Abundances of many elements could be read from spectra without the systematic offsets that local equilibrium introduces in hot and metal-poor stars.
target:
- metric: Abundance correction for Fe, Mg and Ca lines vs a reference non-LTE calculation, 5000–6500 K, [Fe/H] from 0 to −3
  goal: ≤ 0.05 dex
- metric: Wall time for one star with 50 lines of 5 elements, one 64-core CPU node
  goal: ≤ 60 s
- metric: Equivalent widths of strong lines vs the reference, relative error
  goal: ≤ 2%
compute: Each star takes a CPU node for about a minute. Building atomic models for the elements takes a few CPU-weeks and needs careful collision data.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most spectrum codes assume that atoms in a star are in local thermal balance. In many stars, that is a poor assumption. Light escapes from the outer layers and drives atomic levels away from equilibrium, so the lines are stronger or weaker than the equilibrium picture predicts. The effect depends on temperature, gravity and metallicity, and it can shift abundances by a few tenths of a dex. Correcting for it needs a joint solution of the radiation field and the populations of many atomic levels, which is expensive. The task is to build a non-LTE solver that handles a useful set of elements with many lines, reproduces a reference non-LTE calculation, and runs fast enough to be used for a survey.

## Why it matters

Abundance catalogues for metal-poor stars, which record the earliest chemistry of the Galaxy, depend on non-LTE corrections. A solver that applies them consistently across a catalogue makes its element ratios comparable with theory.

## The benchmark

Status: **needed**.

The reference is a published non-LTE calculation for each element, run on a set of model atmospheres spanning the target temperature and metallicity range. The test atmospheres and line sets are chosen after the solver is frozen, and include lines not used in calibration. The harness reports abundance correction errors, equivalent widths, and the wall time of one star on a 64-core node.

## What exists today

Non-LTE calculations for individual elements exist and are used in published catalogues. They are typically done element by element with specialised codes, and each takes hours to days per grid point. Corrections for iron and magnesium are well studied, while others are less certain. A single open solver covering many elements with documented accuracy is not available.

## Where to start

Start with iron alone, using a published atomic model and the reference atmospheres. Solve the coupled radiative transfer and population equations for a few lines at one temperature. Compare the abundance correction with the reference, then extend the temperature range. Add magnesium and calcium only after iron meets the target.

## What counts

Meeting the target means matching the reference abundance corrections to 0.05 dex across the range, with one star under a minute on a 64-core node. Partial credit goes to a solver that meets the target for iron alone, or one that is accurate for hot stars but fails below 4500 K.
