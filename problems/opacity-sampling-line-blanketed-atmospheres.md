---
id: opacity-sampling-line-blanketed-atmospheres
title: Line-blanketed model atmospheres from opacity sampling
short: A way to build the structure of a star's outer layers when millions of spectral lines add up to a large effect.
field: astrophysics
tags:
- model-atmospheres
- opacity-sampling
- line-blanketing
- radiative-equilibrium
- stellar-atmospheres
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Atmosphere grids for metal-rich and hot stars could include the blanketing from all lines, so that the temperature structure matches the spectra that are fitted.
target:
- metric: Temperature structure vs a line-by-line radiative equilibrium reference, outer 10 optical depths, solar-type and metal-rich giants
  goal: ≤ 50 K RMS
- metric: Emergent flux vs the same reference, 300–1000 nm, RMS error
  goal: ≤ 1%
- metric: Wall time for one model atmosphere, one 32-core CPU node
  goal: ≤ 15 min
compute: Each model needs a CPU node for minutes. A grid of a few thousand models needs a cluster for a few weeks.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A star's outer layers are heated and cooled by light. Millions of weak spectral lines absorb a small amount each, and together they can change the temperature structure by a large amount. Standard model atmospheres handle this with an average opacity, and some use an opacity sampling method that picks a representative set of wavelengths. Sampling must be dense enough that the energy balance holds at every depth, but sparse enough that the calculation is affordable. The task is to build a radiative equilibrium solver that uses opacity sampling for the full line list, reproduces a line-by-line reference in temperature and flux, and runs fast enough to fill a grid of models for a survey.

## Why it matters

Spectroscopic surveys of metal-rich and hot stars fit models whose temperature structure depends on the lines. A grid with correct blanketing gives the temperatures and gravities the survey needs.

## The benchmark

Status: **needed**.

The reference is a line-by-line radiative equilibrium calculation for a set of stars at solar and enhanced metallicity, computed with the same atomic data. A test set of stellar parameters not used in building the sampling is chosen after the solver is frozen. The harness reports the temperature structure and emergent flux errors, and the wall time for one model on a 32-core node.

## What exists today

Standard grids of model atmospheres use opacity distribution functions or sampling to treat line blanketing, and they match line-by-line results to a few tens of kelvin in many cases. Accuracy declines for metal-rich stars and in the ultraviolet, where line density is highest. Few sampling schemes have been checked for consistency across the whole parameter space of a grid.

## Where to start

Start with a single solar-type model. Compute the line-by-line opacity at a few depths and choose a sampling of wavelengths that reproduces the mean opacity. Iterate the temperature structure to radiative equilibrium. Compare the result with the reference, then increase the number of sampled points until the temperature error stops improving. Repeat for metal-rich stars.

## What counts

Meeting the target means matching the reference temperature structure to 50 K and the emergent flux to 1%, with one model in fifteen minutes on a 32-core node. Partial credit goes to a solver that meets the flux target alone, or one that works for solar-metallicity stars only.
