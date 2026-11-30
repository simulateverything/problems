---
id: primordial-non-gaussian-initial-conditions
title: Initial conditions for primordial non-Gaussian features
short: A method for starting simulations from a universe with non-random features left over from the early universe, which would change the clustering of galaxies.
field: cosmology
tags:
- initial-conditions
- non-gaussian
- primordial
- bispectrum
- cosmology
difficulty: 59
benchmark: needed
status: open
reviewed: false
unlocks: Surveys could test early-universe models against simulations that carry the same features into the late universe.
target:
- metric: Squeezed-limit bispectrum of the initial field vs the analytic prediction for a local non-Gaussian model, measured on one 64-core CPU node
  goal: ≤ 2%
- metric: Halo bias shift at z = 0 vs a reference set of runs with a validated code at the same non-Gaussian amplitude
  goal: ≤ 5%
- metric: Time to build initial conditions for 2048³ grid points, one H100 GPU
  goal: ≤ 5 min
compute: A GPU for the field build and a CPU cluster for the reference runs. Each model needs its own set of starting states.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The simplest starting states are Gaussian: the density at each point is a random number drawn independently of the others, with the spectrum set by the input. Some early-universe models give non-Gaussian features, which show up as correlations between three or more points. These features are small but can shift the clustering of halos.

To put non-Gaussian features into a simulation, the starting field must carry the right three-point statistics, and the nonlinear evolution must keep them. Building such a field is more costly than a Gaussian one, and the errors from the build can look like real physics if they are not checked.

The ask: an initial conditions method for a local non-Gaussian model that reproduces the analytic three-point signal and gives the expected halo bias shift in the late universe.

## Why it matters

Teams testing early-universe models need simulations that include their predicted features. On day one, a group would build starting states for a chosen model and compare the halo bias with a survey measurement.

## The benchmark

Status: **needed**.

The analytic predictions come from the standard formulas for the model, and the reference runs use a validated code with the same seeds, chosen after the method is frozen. The harness measures the squeezed-limit bispectrum of the initial field, the halo bias shift at z = 0 against the reference, and the build time for 2048³ grid points on one H100 GPU.

## What exists today

Non-Gaussian initial conditions for local models are supported in some codes, mostly on CPUs and for smaller grids. The three-point signal is checked in several papers, but the effect on halo bias is measured for a few models only. GPU builds are rare, and many groups use approximate recipes that match the signal only at large scales.

## Where to start

Start with a Gaussian field and add the local non-Gaussian term in real space, then check its squeezed-limit bispectrum against the analytic prediction. Test the build for small grids on a CPU first, then port the transform to the GPU. Run a set of short boxes to see whether the bias shift is visible above the noise. Scale up to the full run only once the signal is clean.

## What counts

A solution meets the target when the bispectrum, bias and time lines are all met for one stated model. Partial credit goes to a method that meets the bispectrum line on the CPU, or one that meets the bias line on a smaller box.
