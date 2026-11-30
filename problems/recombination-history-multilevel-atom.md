---
id: recombination-history-multilevel-atom
title: Fast, accurate recombination history for CMB codes
short: A fast way to compute how the early universe turned neutral about 380,000 years after the Big Bang, accurate enough for the next generation of CMB data.
field: cosmology
tags:
- recombination
- cmb
- hydrogen
- radiative-transfer
- cosmology
difficulty: 66
benchmark: needed
status: open
reviewed: false
unlocks: CMB codes would reach the accuracy that future experiments need without a slow atomic calculation in every run, and fits would be less biased by recombination errors.
target:
- metric: Max relative error of the free electron fraction x_e(z) for 500 ≤ z ≤ 1600 against a full multilevel-atom radiative transfer reference, ΛCDM and variant models
  goal: ≤ 0.05%
- metric: Max relative error of C_ℓ^TT and C_ℓ^EE for ℓ ≤ 3000 caused by the recombination module, against the reference, ΛCDM models
  goal: ≤ 0.05%
- metric: Wall time for the recombination history of one model, one laptop CPU core
  goal: ≤ 0.1 s
compute: CPU work with a reference recombination code. Atomic data are public. Several months for a strong team, with specialist physics input.
starting_points:
- name: CLASS
  url: https://github.com/lesgourg/class_public
  note: Standard solver whose recombination module is the usual point of comparison.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

About 380,000 years after the Big Bang, the hot plasma of protons and electrons cooled enough to form neutral atoms. This epoch, called recombination, sets the shape of the CMB. Its timing and speed control the peaks and the damping of the CMB power spectrum.

Accurate recombination means following many atomic energy levels and the light they emit and absorb. The light can escape or be re-absorbed, which changes how the gas evolves, so the atoms cannot be treated in isolation. Full calculations of this kind are accurate but slow, and CMB codes use faster approximations fitted to them.

The problem asks for a recombination module that is fast and matches a full multilevel calculation at the accuracy that future CMB experiments need. It must include the main corrections, such as the escape of Lyman-alpha photons, and stay accurate when the baryon density and helium abundance change.

## Why it matters

CMB analysts and teams preparing for new CMB experiments would use it on day one. They need a recombination history that is accurate and quick to call inside a sampler, so that recombination uncertainty does not limit their constraints.

## The benchmark

Status: **needed**.

The reference is a full multilevel-atom radiative transfer code of the HyRec or CosmoRec type, run on a grid of ΛCDM and variant models with varied baryon density and helium abundance. Training models are fixed before freezing. A held-out set is chosen by the benchmark keepers after freezing, with helium fractions and baryon densities outside the training set. The harness compares x_e(z) and the CMB spectra with the reference, and times one model on one laptop CPU core.

## What exists today

Standard CMB codes use either a fitted recombination approximation or a full multilevel code. The full codes are accurate to the level needed for current data but slow to call in a fit. The fitted approximation is faster but carries its own errors, which matter at high precision. A module that is both fast and accurate enough for future experiments, with error bars tested on new inputs, is not yet a standard tool.

## Where to start

Start by reproducing the reference x_e(z) for the standard model, and find which atomic transitions matter at each stage. Build a reduced set of levels, or a fitted correction for Lyman-alpha escape and two-photon decay. Compare against the reference over the variant grid. Test sensitivity to the helium fraction first, since errors there are common.

## What counts

Meets the target if all three lines pass. Partial credit for x_e(z) accuracy with the CMB line missed, or for accuracy on the standard model only.
