---
id: bayesian-skyrme-functional-calibration
title: Bayesian calibration of a nuclear density functional
short: A tool that fits the constants of a nuclear energy functional to masses and radii, and reports a range of plausible values.
field: nuclear
tags:
- density-functional
- bayesian-calibration
- skyrme
- uncertainty
- nuclear-masses
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Every functional could ship with a fitted set of constants and honest error bars, so predictions for unmeasured nuclei come with a spread.
target:
- metric: Posterior predictive coverage of held-out binding energies and charge radii, nuclei not in the fit
  goal: ≥ 90% inside the 95% band
- metric: Wall time for one full calibration with emulated mean-field runs, one 64-core CPU node
  goal: ≤ 72 hours
- metric: Agreement with a reference sampler on a reduced data set, posterior mean of each constant
  goal: ≤ 0.5 of the posterior width
compute: Thousands of mean-field evaluations, made cheap with an emulator trained on a set of full runs. Needs a CPU node, public mass and radius data, and a reference sampler.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A nuclear energy density functional is a formula with a few tens of constants that gives the energy of any nucleus in mean-field theory. The constants are fitted to binding energies and radii. The fit is costly, because each evaluation runs a full mean-field calculation for many nuclei. Most published fits give one best set of constants, so predictions for nuclei far from the fitted data look more certain than they are. The problem asks for a calibration tool that uses emulators to speed up the fit, samples the posterior of the constants, and checks that the predictive bands cover nuclei held out from the fit.

## Why it matters

Groups that run global mean-field calculations would use the posterior to attach honest bands to their predictions for unmeasured nuclei. On day one, a user supplies a functional and a data set, and gets constants with a band for each mass or radius they need.

## The benchmark

Status: **needed**.

Reference data are public binding energies and charge radii from the standard mass and radius compilations. A reference run uses a slow sampler on a reduced data set to check the emulator-based posterior. The benchmark fixes the data subset and priors before the freeze. A held-out set of nuclei, chosen by the benchmark keepers after the freeze, is used for the coverage test. The harness reports coverage, run time on one 64-core CPU node, and agreement with the reference posterior.

## What exists today

Bayesian calibrations of density functionals have been published for several functional families, and they show that predictions far from the fitted nuclei have wide spreads. Emulators are now used in some of these studies. Most workflows are tied to one functional and are not packaged for reuse. Few tools handle the functional and the data uncertainty consistently in one open package.

## Where to start

Start with one Skyrme-type functional and a small set of spherical nuclei. Fit a handful of constants to binding energies and radii, using a fast spherical mean-field code. Train an emulator on a few dozen full runs, and check its error against the full model. Sample the posterior, and compare with a slow reference chain on the same subset. Then check the coverage on nuclei held out from the fit, and widen the bands only where the test requires.

## What counts

The target is met when coverage of held-out nuclei is at least 90% within the 95% band, the calibration fits the time limit, and the posterior means agree with the reference within half a posterior width. Partial credit goes to a correct posterior for spherical nuclei alone, or to an emulator that passes the accuracy check.
