---
id: rapid-rotator-anisotropic-wind-2d
title: Two-dimensional wind model for rapidly rotating massive stars
short: A model of how the wind of a fast-spinning massive star differs between its equator and its poles.
field: astrophysics
tags:
- stellar-winds
- rapid-rotation
- massive-stars
- 2d-hydrodynamics
- anisotropy
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Models of rotating massive stars could include the lower mass loss at the poles and the stronger loss at the equator, which changes angular momentum and final stellar spins.
target:
- metric: Equatorial to polar mass-loss ratio vs a 2D reference hydrodynamic calculation, rotation rates up to 80% of breakup
  goal: ≤ 20% error
- metric: Angular momentum loss rate vs the same reference, relative error
  goal: ≤ 25%
- metric: Wall time for one 2D wind solution on a 512 × 256 grid, one H100 GPU
  goal: ≤ 2 h
compute: A solution takes one GPU for a few hours. A small set of rotation rates takes a GPU node for a week.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Fast rotation flattens a massive star, and its surface is hotter at the poles and cooler at the equator. The radiation that drives the wind depends on temperature, so the wind is stronger in some directions than in others. The equator loses more mass and more angular momentum than the poles, and this changes how the star spins up or down as it evolves. One-dimensional models cannot show this. Two-dimensional hydrodynamic calculations can, but they take days per model and must be checked against each other. The task is to build a two-dimensional wind model that uses the surface temperature and gravity variation, reproduces a reference calculation of the anisotropy, and runs fast enough to be used in evolution models.

## Why it matters

Stellar evolution teams that model rotating massive stars need the change in mass and spin across their surface. A tested 2D wind rule would let them include the anisotropy in population grids without running full 2D calculations.

## The benchmark

Status: **needed**.

The reference is a set of two-dimensional hydrodynamic wind calculations for rotating massive stars at rotation rates up to 80% of breakup, using the same surface temperature and gravity variation. Test rotation rates not used in calibration are chosen after the model is frozen. The harness reports the equator to pole mass-loss ratio, the angular momentum loss error, and the wall time on one H100.

## What exists today

Two-dimensional wind calculations for rotating hot stars exist, and they show a clear equator-enhanced wind at high rotation. One-dimensional evolution models use a simple scaling with rotation that is not tied to these calculations. Few open tools provide a fast anisotropic wind rule checked against the 2D results.

## Where to start

Begin with a slowly rotating star and a fixed radiative driving. Compare the wind rate in the equatorial and polar directions with a reference 2D calculation. Add the surface temperature variation and then the rotation rate. Fit a simple rule to the anisotropy and test it at rotation rates not used in the fit.

## What counts

Meeting the target means matching the reference equator to pole mass-loss ratio within 20% and the angular momentum loss within 25%, with a 2D solution in two hours on one H100. Partial credit goes to a rule that meets the target for slow rotators only.
