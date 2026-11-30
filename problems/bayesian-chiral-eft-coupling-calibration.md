---
id: bayesian-chiral-eft-coupling-calibration
title: Bayesian calibration of chiral EFT coupling constants
short: A tool that fits the constants of nuclear forces to data and returns a range of plausible values, not one number.
field: nuclear
tags:
- chiral-eft
- bayesian-inference
- calibration
- low-energy-constants
- emulator
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Every new interaction could ship with a fitted set of constants and an honest spread, so that predictions from different groups can be compared fairly.
target:
- metric: Posterior predictive coverage of held-out scattering observables, nucleon-nucleon data below 300 MeV lab energy
  goal: ≥ 90% of points inside 95% band
- metric: Wall time for one full posterior run with emulators, one 64-core CPU node
  goal: ≤ 48 hours
- metric: Agreement with a reference Markov chain Monte Carlo run on the same data and priors, posterior mean of each constant
  goal: ≤ 0.5 of the posterior width
compute: Many thousands of model evaluations, made cheap by emulators trained on a set of full calculations. Needs a CPU node, public scattering data, and a reference sampler.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Chiral effective field theory builds the forces between nucleons from a systematic expansion. Each term in the expansion has a constant, called a low-energy constant, that must be fitted to data. The fit is hard for two reasons. Each model evaluation is costly, and the data themselves have uncertainties that are often not well stated. The usual approach gives one best set of constants without a spread, so predictions look more certain than they are. The problem asks for a calibration tool that uses emulators to speed up the fit, samples the posterior of the constants, and checks that the resulting bands cover held-out data at the stated rate. It should treat the truncation of the expansion explicitly.

## Why it matters

Groups that build and use nuclear interactions would use the posterior to report predictions with honest bands. On day one, a user feeds in scattering data and gets a set of constants with a band for each prediction they care about.

## The benchmark

Status: **needed**.

Reference data are public nucleon-nucleon scattering measurements, with their published uncertainties. A reference run uses a slow Markov chain sampler on the full model, for a small fixed data subset, to check the emulator-based posterior. The benchmark fixes the data subset and priors before the freeze. A held-out set of energies and observables, chosen by the benchmark keepers after the freeze, is used for the coverage test. The harness reports coverage, run time on one 64-core CPU node, and the agreement with the reference posterior.

## What exists today

Bayesian calibration of chiral constants has been done for two-nucleon forces and for some three-nucleon terms, using emulators and sampling. Published fits show that the spread of predictions can be large once the truncation error is included. Most open workflows are one-off scripts tied to one interaction family. Few tools are general, and the handling of truncation and of data uncertainties still varies between groups.

## Where to start

Start with the two-nucleon chiral interaction at one order, and fit a handful of constants to a small set of scattering data. Use a Gaussian-process or polynomial emulator trained on a few dozen full runs, and check its error against the full model. Sample the posterior with an affine-invariant or nested sampler, and compare with a slow reference chain on the same subset. Add the truncation error as an extra term in the likelihood. Then check the coverage of held-out energies, and widen the bands only where the test says it is needed.

## What counts

The target is met when coverage of held-out points is at least 90% within the 95% band, the run fits the time limit, and the posterior means agree with the reference chain within half a posterior width. Partial credit goes to a correct posterior for a single partial wave, or to an emulator that passes the accuracy check on one order of the expansion.
