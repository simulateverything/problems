---
id: igm-thermal-history-emulator-x-ray-heating
title: Emulator for the intergalactic gas temperature from early heating
short: A fast stand-in for how hot the gas between galaxies became during reionization, which sets the 21-cm signal and the Lyman-alpha forest.
field: cosmology
tags:
- intergalactic-medium
- x-ray-heating
- gas-temperature
- emulator
- 21-cm
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Models of the early heating of the universe could be fitted to 21-cm and forest data directly, with the gas temperature included as a fitted quantity.
target:
- metric: Gas temperature as a function of redshift from 5 to 30, max relative difference against a full radiative and X-ray heating calculation, held-out models inside the prior
  goal: ≤ 2%
- metric: Evaluation time for the thermal history at 100 redshifts, one laptop CPU core
  goal: ≤ 1 ms
- metric: Max relative error of the gas temperature for source models 20% beyond the prior, against the reference, same redshift range
  goal: ≤ 5%
compute: CPU work with a reference heating code for the training set. A few weeks of work for a strong engineer.
starting_points:
- name: 21cmFAST
  url: https://github.com/21cmfast/21cmFAST
  note: Includes an X-ray heating model that serves as a reference for the emulator.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

After the first stars and black holes formed, their X-rays and ultraviolet light heated the gas between galaxies. The temperature of this gas sets the 21-cm absorption signal, and it changes how the Lyman-alpha forest looks. The heating depends on the X-ray luminosity of the sources, their spectrum, and how much of the radiation escapes into the gas.

Computing the thermal history needs a calculation that follows the heating and ionization together, which is costly for each model. Parameter studies need it at many values of the source properties.

The problem asks for an emulator that gives the gas temperature as a function of redshift for a family of source models, accurate against a full heating calculation, and fast enough to use in a fit.

## Why it matters

Teams fitting models of early heating to 21-cm and forest data would use it on day one. The temperature history is a key input to both, and the emulator makes the joint fit practical.

## The benchmark

Status: **needed**.

Reference thermal histories come from a full heating calculation for source models drawn before freezing. A held-out set is drawn from the prior, and a second set drawn after freezing by the benchmark keepers reaches 20% beyond the prior edges. The harness compares the gas temperature over redshift 5 to 30 and times the evaluation on one laptop CPU core.

## What exists today

Semi-numerical codes compute the thermal history with simplified heating, and full calculations with radiative transfer exist but are costly. Emulators for the thermal history have been built for specific source families, and their error is usually quoted as a typical value. A general emulator with a tested error across the prior is not yet standard.

## Where to start

Compute the thermal history for a Latin hypercube of source models, using a full heating calculation. Fit the log temperature with a smooth emulator in redshift and source parameters. Check the fit on held-out models, and at the prior edges. Build the error band from the residuals, and widen it where the training is sparse.

## What counts

Meets the target if all three lines pass on the held-out models. Partial credit for accuracy inside the prior over part of the redshift range, or for speed met with the outside-prior error missed.
