---
id: three-d-convection-overshoot-calibration
title: Three-dimensional convection simulator for overshoot calibration
short: A 3D fluid simulation of convection inside a star, used to set the rules that 1D stellar models rely on.
field: astrophysics
tags:
- stellar-convection
- 3d-hydrodynamics
- overshoot
- mixing-length
- gpu
difficulty: 78
benchmark: needed
status: open
reviewed: false
unlocks: One-dimensional stellar models could be calibrated against convection that is actually simulated in 3D, replacing guesses for how far convective layers reach.
target:
- metric: Overshoot depth at the convective boundary vs a higher-resolution 3D reference run, solar-type envelope
  goal: within 10%
- metric: Entropy profile in the convection zone vs the same reference run, RMS error
  goal: ≤ 2%
- metric: Wall time for 10 convective turnover times on a 256³ grid, one H100 GPU
  goal: ≤ 24 h
compute: Each production run uses one GPU for a day. Calibration needs a few dozen runs at different stellar parameters, so a GPU node for a month.
starting_points:
- name: MESA documentation
  url: https://docs.mesastar.org
  note: The 1D code that uses the convection prescriptions this calibration would set.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Convection carries heat in stars. Hot gas rises, cools and sinks, and it churns the layers it touches. In a one-dimensional model, the convective zone is given a sharp edge, with a free parameter called the mixing length setting how the flow is averaged. In reality, moving gas overshoots into the layers above and below, mixing them and changing the star's age and surface abundances. Three-dimensional simulations can show how far the overshoot reaches, but they cover only a short time and a small patch of the star. The task is to build a 3D solver that handles the low-Mach stratified flow, runs long enough to measure the mean structure, and produces overshoot depths that a 1D code can be calibrated to.

## Why it matters

Stellar modellers choose overshoot values by hand. Asteroseismology and eclipsing binaries show these choices matter for ages of stars and clusters. A calibrated 3D result lets them pick values from a physical argument rather than from a fit to a few stars.

## The benchmark

Status: **needed**.

Reference runs come from a higher-resolution simulation of the same stellar envelope, run with a different numerical scheme. The test set is a small grid of envelopes at parameters not used in calibration, fixed before the solver is written. The harness reports overshoot depth and entropy profile errors against the reference, plus wall time on one H100 GPU.

## What exists today

Several research codes simulate stellar convection in 3D, using anelastic or fully compressible equations. They can run short cases of a few turnover times. Mean-structure results from these codes are widely used but sensitive to resolution and to the boundary conditions. Few have been run systematically across a range of stellar parameters, and their overshoot values differ from each other beyond the stated errors.

## Where to start

Start with a single solar-type envelope in a box, with a stratified profile and a fixed flux. Use a low-Mach or anelastic formulation so that the time step is set by the flow rather than sound speed. Check the solver against a known test case, such as a laminar convective cell, before building the full run. Average over horizontal planes and many turnover times once the run is stable.

## What counts

Meeting the target means matching the reference overshoot depth to within 10% and the entropy profile to within 2%, at 24 hours or less per run on one H100. Partial credit goes to a solver that reproduces the entropy profile alone, or one that matches the reference on a single envelope but not across the grid.
