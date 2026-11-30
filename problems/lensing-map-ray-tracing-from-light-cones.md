---
id: lensing-map-ray-tracing-from-light-cones
title: Weak lensing maps from light cones with multiple-plane ray tracing
short: A method that turns a simulated light cone into lensing maps accurate enough for weak lensing surveys, at a cost that allows many realizations.
field: cosmology
tags:
- weak-lensing
- ray-tracing
- light-cone
- convergence-maps
- mocks
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Lensing survey teams could produce many realistic lensing maps for covariance and pipeline tests, which the current cost makes difficult.
target:
- metric: Max relative difference in the convergence power spectrum for ℓ ≤ 3000 against a full multiple-plane ray-traced reference, 20 random light cones
  goal: ≤ 1%
- metric: Wall time for one all-sky convergence map at nside = 8192 from a light cone, one 64-core CPU node
  goal: ≤ 30 min
- metric: Non-Gaussian convergence statistics, skewness and kurtosis at 1 arcmin smoothing, relative difference from the reference, 20 light cones
  goal: ≤ 5%
compute: CPU cluster time for the reference ray tracing, plus a light cone from an N-body or approximate simulation. A few months of work.
starting_points:
- name: healpy
  url: https://github.com/healpy/healpy
  note: Standard tools for HEALPix sky maps, used to build and store the maps.
- name: pyccl
  url: https://github.com/LSSTDESC/CCL
  note: Provides the linear and Limber lensing spectra for checks.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Weak lensing measures how the images of distant galaxies are bent by the mass between them. The bending builds up along the line of sight, so a lensing map needs the matter distribution at every distance. A simulated light cone gives this, and ray tracing through it produces maps of the convergence, the quantity that sets the shear.

Accurate ray tracing requires many thin mass slices and careful handling of the paths of light rays. Simple methods, such as the Born approximation, are fast but can be wrong at the level that matters for the non-Gaussian tails of the maps. The full calculation is accurate but costly for every light cone.

The problem asks for a method that produces convergence maps from a light cone, accurate to the level of a full multiple-plane calculation, at a cost that allows many realizations.

## Why it matters

Lensing survey teams would use it on day one to produce mock maps for covariance estimates and to test their map-level statistics. They use these mocks to check whether their analysis recovers the input cosmology.

## The benchmark

Status: **needed**.

Reference maps come from a full multiple-plane ray-tracing calculation through 20 light cones from N-body simulations, with the light-cone setup fixed before freezing. A held-out set of light cones is chosen by the benchmark keepers after freezing, with cosmologies not used in tuning. The harness compares the convergence power spectrum and the non-Gaussian statistics. Timing is measured for one all-sky map at nside = 8192 on one 64-core CPU node.

## What exists today

Multiple-plane ray tracing is standard in simulation codes, and linear or Born-level predictions are available in theory codes. The Born approximation is accurate on large scales and fails in the tails, while the full calculation costs a lot per light cone. Fast approximate schemes exist, but their non-Gaussian statistics are checked only in part. A method that is fast, accurate in the tails and general enough for many realizations is not yet standard.

## Where to start

Start with a single light cone and a multiple-plane calculation at fine slicing, and find the slicing at which the power spectrum converges. Compare the Born approximation and a cheap correction against it. Then compare the skewness and kurtosis, which carry the tail errors. Build the fast method from a coarse slicing with a fitted correction, and test on held-out light cones.

## What counts

Meets the target if all three lines pass on the held-out light cones. Partial credit for the power spectrum line met with the non-Gaussian line missed, or for speed met at lower resolution only.
