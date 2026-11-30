---
id: non-equilibrium-ionization-x-ray-spectra
title: Non-equilibrium X-ray spectra of shocked supernova plasma
short: A quick way to predict the X-ray light from hot gas that has been shocked but is not yet fully ionised.
field: astrophysics
tags:
- x-ray-spectra
- non-equilibrium-ionization
- supernova-remnants
- shocked-plasma
- atomic-data
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: X-ray observations of remnants could be fitted with models that include the ionisation state of the gas, which tells how old the shock is and what the gas is made of.
target:
- metric: Ionisation fractions and line fluxes vs a reference non-equilibrium ionisation code, shock ages 10–10000 years
  goal: ≤ 5% error
- metric: Recovered electron temperature and ionisation age from synthetic spectra, bias
  goal: ≤ 10%
- metric: Time to compute the spectrum for one plasma state, one laptop CPU
  goal: ≤ 0.5 s
compute: A laptop is enough. Building the atomic rate tables takes a few CPU-days on a cluster.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When a shock heats gas, the electrons heat quickly but the ions take much longer to reach their final charge states. For a young remnant, the X-ray spectrum is set by this incomplete ionisation, and the lines it shows depend on how long the gas has been shocked. Reading the spectrum requires a model that tracks each ionisation stage over time, with the rates of ionisation and recombination. These models are standard but slow when fitted to spectra for many regions. The task is to build a fast spectrum model for non-equilibrium plasma that matches a reference ionisation code, and that recovers the temperature and age from synthetic spectra.

## Why it matters

X-ray astronomers fit remnant spectra to measure the ages and chemistry of shocked gas. A fast model makes those fits practical across all regions of a remnant, and not only a few.

## The benchmark

Status: **needed**.

The reference is a published non-equilibrium ionisation code run on a grid of shock ages and temperatures, with its atomic data. Test conditions not used to build the tables are chosen after the model is frozen. The harness reports the ionisation fraction and line flux errors, the recovered temperature and age bias from synthetic spectra, and the time for one spectrum on a laptop CPU.

## What exists today

Non-equilibrium ionisation spectral codes are used in many remnant analyses. They are accurate for the atomic data they use, but their results depend on the data version and on the treatment of recombination. Fast approximations exist for fitting, and their behaviour at young ages is not well tested.

## Where to start

Begin with a single element, such as oxygen, at one temperature and one shock age. Compare the ionisation fractions with the reference. Add the next elements and then the line emission. Check the recovered age from synthetic spectra at the end.

## What counts

Meeting the target means matching ionisation fractions and line fluxes within 5% and recovering temperatures and ages within 10%, with one spectrum in half a second on a laptop CPU. Partial credit goes to a model that meets the target for oxygen-rich plasma only.
