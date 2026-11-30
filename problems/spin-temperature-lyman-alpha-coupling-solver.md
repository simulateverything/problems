---
id: spin-temperature-lyman-alpha-coupling-solver
title: Spin temperature and Lyman-alpha coupling in fast 21-cm predictions
short: A fast way to compute how the spin temperature of hydrogen couples to the gas and radiation, which sets the strength of the 21-cm signal.
field: cosmology
tags:
- spin-temperature
- lyman-alpha-coupling
- 21-cm
- hydrogen
- reionization
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Fast 21-cm predictions could include the coupling physics in every model, instead of assuming it, which removes a major source of uncertainty in the signal.
target:
- metric: Spin temperature as a function of redshift, max relative difference against a full radiative transfer treatment of the Lyman-alpha coupling, 10 source models, 20 redshifts
  goal: ≤ 2%
- metric: Wall time for the spin temperature history of one model, one laptop CPU core
  goal: ≤ 0.1 s
- metric: Global 21-cm signal at the absorption trough, absolute difference in brightness temperature against the reference, 10 source models
  goal: ≤ 1 mK
compute: CPU work with a reference radiative transfer for the coupling. A few months of work for a strong team.
starting_points:
- name: 21cmFAST
  url: https://github.com/21cmfast/21cmFAST
  note: Computes the spin temperature and coupling in a semi-numerical framework, useful as a comparison.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The 21-cm signal depends on the spin temperature of neutral hydrogen, which sets how strongly it absorbs or emits at 21 cm. The spin temperature is coupled to the gas temperature and to the radiation. Before the first galaxies formed, the coupling came from collisions. Afterwards it came mostly from Lyman-alpha photons from the first stars, which drive the spin temperature through the Wouthuysen-Field effect.

The coupling depends on the number of Lyman-alpha photons, on how they scatter, and on the gas temperature. Computing it accurately needs a radiative transfer treatment, which is costly for each model.

The problem asks for a fast spin temperature solver that includes the Lyman-alpha coupling, reproduces a full radiative transfer treatment over a range of source models, and gives the global 21-cm signal to a stated accuracy.

## Why it matters

Teams predicting the global 21-cm signal and its absorption trough would use it on day one. Coupling is one of the largest uncertainties in these predictions, and a fast solver lets them explore it across source models.

## The benchmark

Status: **needed**.

Reference spin temperatures come from a full radiative transfer treatment of the Lyman-alpha coupling for 10 source models, with the models fixed before freezing. A held-out set of source models is chosen by the benchmark keepers after freezing, with source spectra and efficiencies outside the training set. The harness compares the spin temperature at 20 redshifts and the global signal at the trough. Timing is measured on one laptop CPU core.

## What exists today

Semi-numerical codes compute the spin temperature with approximate coupling. Full radiative transfer treatments of the Lyman-alpha coupling exist in research and are accurate but costly for each model. The approximations are used widely and their error near the absorption trough is discussed, but a fast method with a validated error across source models is not yet standard.

## Where to start

Start with one source model, and compare the spin temperature from an approximate coupling against the full treatment. Add the dependence on the Lyman-alpha flux and the gas temperature, and find the terms that carry the error. Fit a correction to the approximation, and test it on the held-out source models. Check the global signal at the trough.

## What counts

Meets the target if all three lines pass on the held-out source models. Partial credit for the spin temperature met at a subset of redshifts, or for the trough signal met for one source family only.
