---
id: lyman-alpha-forest-flux-power-emulator
title: Emulator for the Lyman-alpha forest flux power spectrum
short: A fast stand-in for the pattern of absorption in distant quasar spectra, from which the gas between galaxies can be measured.
field: cosmology
tags:
- lyman-alpha-forest
- intergalactic-medium
- emulator
- flux-power
- quasars
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Constraints on the neutrino mass, dark matter and the thermal state of the gas could be fitted to Lyman-alpha data with a model that runs in seconds, not hours.
target:
- metric: Max relative error of the one-dimensional flux power spectrum for 0.001 ≤ k ≤ 0.1 s/km, redshifts 2 to 4.5, against full hydrodynamical simulations, held-out models inside the prior
  goal: ≤ 2%
- metric: Evaluation time for the flux power at 10 redshifts, one laptop CPU core
  goal: ≤ 1 s
- metric: Max relative error of the thermal parameters inferred from mock data, against the input values in the simulations, 50 mock datasets
  goal: ≤ 5%
compute: A training set of hydrodynamical simulations of the intergalactic gas, which is a cluster job. A year for a team.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Light from distant quasars passes through clouds of hydrogen on its way to us. The clouds absorb light at a wavelength set by their redshift, which produces a dense pattern of absorption lines, the Lyman-alpha forest. The statistics of this pattern trace the density and temperature of the gas between galaxies, and they are one of the best probes of the small-scale matter distribution.

Turning a model into a prediction for the forest needs hydrodynamical simulations that include the gas heating, the ultraviolet background and the way the gas responds to pressure. These simulations are expensive, and an analysis that varies many parameters needs many of them.

The problem asks for an emulator of the flux power spectrum that is accurate against full simulations across the prior, and that can be used directly in a fit to data.

## Why it matters

Cosmologists testing neutrino mass and warm dark matter with the forest would use it on day one. It lets them run the full set of thermal and cosmological parameters against quasar data.

## The benchmark

Status: **needed**.

Training data are hydrodynamical simulations of the intergalactic gas, with parameter sets chosen before freezing. A held-out set is drawn from the prior, and a second set drawn after freezing by the benchmark keepers reaches beyond the training range. The harness compares the one-dimensional flux power over the stated k and redshift range, and tests parameter recovery on 50 mock datasets built from the simulations. Timing is measured on one laptop CPU core.

## What exists today

Emulators for the Lyman-alpha flux power exist and have been used in neutrino and dark matter analyses. They are trained on a fixed set of simulations and are accurate in that range. Their error is often quoted as a typical value, and their behaviour for very different thermal histories is less often tested. A general emulator with a tested error and a validated parameter recovery is not yet standard.

## Where to start

Start with a set of simulations that vary the cosmological and thermal parameters over the prior, and compute the flux power at each redshift. Fit the log flux power with a smooth emulator, and check it on held-out simulations. Then build mock quasar spectra with noise, and test the parameter recovery. Widen the error band where the training is sparse.

## What counts

Meets the target if all three lines pass on the held-out set. Partial credit for the flux power accuracy met at a subset of redshifts, or for the speed line met with recovery checked on one thermal model only.
