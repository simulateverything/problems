---
id: ejecta-mixing-turbulence-model
title: Sub-grid mixing model for supernova ejecta
short: A rule for how fast the inside and outside of an exploding star's debris mix, which changes how its light looks.
field: astrophysics
tags:
- ejecta-mixing
- turbulence
- supernovae
- subgrid-model
- instabilities
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Light curves from simulations could follow the mixing of heavy and light material, so that the early and late light of supernovae is predicted with the right chemistry in the right places.
target:
- metric: Mixing width of the ejecta at ten seconds after explosion vs a resolved 3D instability reference, relative error
  goal: ≤ 20%
- metric: Velocity distribution of the ejected material vs the same reference, RMS error
  goal: ≤ 5%
- metric: Overhead of the sub-grid model on a 3D explosion run, one H100 GPU
  goal: ≤ 10%
compute: Resolved reference runs take a GPU node for a few weeks. Calibration needs about ten such runs.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When an explosion pushes dense material into light material, instabilities form at the boundary and the two mix. The mixing sets how far heavy elements are carried outward, which changes the colour and the spectra of the supernova. Resolving the small scales of the mixing in a full 3D explosion is impossible, so simulations use sub-grid models that add turbulence and mixing with a tuned coefficient. These coefficients differ between codes and are checked against a few resolved runs. The task is to build a sub-grid mixing model that follows from the local turbulence and velocity jump, and reproduces the mixing width and velocity distribution of resolved three-dimensional instability calculations.

## Why it matters

Light curves and spectra of supernovae depend on where the heavy elements are. Modellers who fit these observables need a mixing rule that does not depend on a tuned coefficient for each explosion.

## The benchmark

Status: **needed**.

The reference is resolved three-dimensional simulations of ejecta instabilities at several density contrasts, run with the same initial conditions. Density contrasts not used in calibration are generated after the model is frozen. The harness reports the mixing width error, the velocity distribution error, and the cost of the sub-grid model in a full 3D explosion run.

## What exists today

Sub-grid mixing models are used in several full explosion simulations. Their coefficients are fitted to a few resolved runs and differ by factors of order unity between codes. Resolved runs of the instability exist for limited density contrasts, and the sub-grid models have not been checked widely across them.

## Where to start

Begin with a single density interface in a two-dimensional resolved run. Measure the mixing width over time and fit a simple turbulent diffusion model. Then move to three dimensions, add a second density contrast, and test the model on a third that was not used in the fit.

## What counts

Meeting the target means matching the resolved mixing width within 20% and the velocity distribution within 5%, with overhead below 10% in a 3D explosion run. Partial credit goes to a model that meets the width target in two dimensions only.
