---
id: synthetic-fluctuation-diagnostics-gyrokinetic
title: Synthetic turbulence diagnostics for gyrokinetic simulations
short: An open code that turns simulated turbulence into the signals that fluctuation diagnostics measure, so simulated turbulence can be compared with data directly.
field: plasma
tags:
- synthetic diagnostic
- turbulence
- gyrokinetics
- fluctuations
- validation
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Turbulence simulations could be tested against measured fluctuation spectra and correlations, not only against heat fluxes that are hard to measure.
target:
- metric: Synthetic density-fluctuation spectrum vs a full line-of-sight reference from the same simulation, held-out cases
  goal: Within 15% of reference
- metric: Measured-to-simulated spectrum agreement on published discharges, with stated errors
  goal: Within stated errors for ≥ 75% of channels
- metric: Wall time for one simulated time series of a turbulence run, one H100 GPU
  goal: ≤ 1 hour
compute: The turbulence run itself is the main cost and takes many GPU-hours. Producing the synthetic signals from its output adds an hour on one GPU.
starting_points:
- name: GX
  url: https://bitbucket.org/gyrokinetics/gx
  note: GPU-native gyrokinetic code whose output can be used to build synthetic fluctuation signals.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Turbulence in a tokamak makes small fluctuations in density, temperature and magnetic field. Diagnostics such as beam emission and reflectometry measure these fluctuations along a line of sight, and their spectra show which scales are active. A turbulence simulation predicts the same thing, but in a different form.

To compare the two fairly, the simulation output must be converted to the line-of-sight signals the instrument would see, including the spatial filtering of the diagnostic. Without that step, a simulation can look too strong or too weak for reasons that have nothing to do with the physics.

This problem asks for an open code that converts gyrokinetic output into synthetic fluctuation signals, including the instrument's spatial filter. It must match a full line-of-sight reference from the same simulation, and it must work on published discharges with stated errors.

## Why it matters

Turbulence teams need to check their simulations against measured fluctuations, not only against inferred heat fluxes. On day one, a team would convert a finished run into synthetic signals and compare the spectrum with the measured one from the matching discharge.

## The benchmark

Status: **needed**.

Reference data are line-of-sight fluctuation spectra computed from the same simulations with a full line-of-sight calculation, and measured spectra from published discharges with their stated errors. A held-out set of simulations is generated with a fixed seed after the code is frozen, and each synthetic spectrum is checked against the full calculation. Measured spectra are used only as a final check.

The harness reports spectrum error, measured-data agreement and wall time on one H100 GPU.

## What exists today

Synthetic fluctuation diagnostics are used by several turbulence groups, typically with in-house codes tied to one diagnostic. Some have been compared with measured spectra in individual studies. Honest status: the approach is established, but an open code covering several diagnostics with checked spatial filters is not standard.

## Where to start

Start with a single diagnostic, such as beam emission, and write the line-of-sight integral with its spatial filter for a simple simulation. Compare with the full calculation on held-out cases. Add a second diagnostic only after the first passes. Compare with a published measured spectrum and report the channels that disagree most.

## What counts

A code that meets the spectrum targets on held-out simulations and the measured-agreement target on published discharges, in an hour on one GPU, meets the goal. Partial credit goes to a code that covers one diagnostic and meets the simulation target.
