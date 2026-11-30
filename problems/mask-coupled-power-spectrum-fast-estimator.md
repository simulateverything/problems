---
id: mask-coupled-power-spectrum-fast-estimator
title: Fast mask-coupled power spectrum estimator for survey footprints
short: A quick and exact way to measure the clustering of a galaxy or lensing map that covers only part of the sky.
field: cosmology
tags:
- mask
- power-spectrum
- pseudo-cl
- survey-geometry
- estimator
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Analysts could measure power spectra on real survey footprints for many mock maps at once, which speeds up both pipeline tests and covariance estimates.
target:
- metric: Max relative error in the mask-deconvolved power spectrum for ℓ ≤ 3000 against an exact reference computed with a high-precision estimator, on 100 random masks and maps
  goal: ≤ 0.1%
- metric: Wall time per map on a HEALPix grid with nside = 4096, one 64-core CPU node
  goal: ≤ 1 s
- metric: Bias in the recovered power spectrum on 500 simulated Gaussian maps with a known input spectrum, max relative bias, one 64-core CPU node
  goal: ≤ 0.2%
compute: CPU work, plus a reference estimator for the checks. A few months of engineering.
starting_points:
- name: NaMaster
  url: https://github.com/LSSTDESC/NaMaster
  note: A widely used mode-coupling estimator for masked sky maps, useful as a reference.
- name: healpy
  url: https://github.com/healpy/healpy
  note: Python tools for HEALPix sky maps.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Survey maps almost never cover the whole sky. Survey masks remove bright stars, dusty regions and areas that were not observed. A mask changes the power spectrum of a map: it mixes the modes together and adds structure that is not in the sky. Correcting for this is needed before the clustering can be compared with theory.

The standard approach is to compute a coupling matrix for each mask and invert it, which is accurate but can be slow when repeated for many maps or many masks. Approximate corrections are faster but can bias the result on the scales that matter for tests of cosmology.

The problem asks for an estimator that corrects for an arbitrary mask quickly, is accurate against an exact reference, and can handle many maps that share one footprint.

## Why it matters

Survey teams would use it on day one to measure clustering in their real footprints, and to test their pipeline on mock maps. A fast estimator makes it practical to run the full measurement many times.

## The benchmark

Status: **needed**.

Reference power spectra come from a high-precision estimator on 100 random masks and maps, fixed before freezing. A held-out set of survey-like masks is chosen by the benchmark keepers after freezing, with footprints not seen in tuning. The harness checks bias on 500 Gaussian maps with a known input spectrum, and compares the mask-corrected spectrum with the reference. Timing is measured on one 64-core CPU node at nside = 4096.

## What exists today

NaMaster and related codes compute mode-coupled power spectra for masked maps, and they are standard in the field. The cost of the coupling calculation is mostly paid once per mask, but many maps still need many inversions. Faster approximations, such as simple mask-weighted estimators, are used for quick looks but have known biases at high multipoles. A fast, exact estimator for arbitrary masks with a checked bias is not yet a standard tool.

## Where to start

Start with the coupling matrix for one mask, and check the estimator against NaMaster on a few simple masks. Then cache the matrix inverse for a footprint and apply it to batches of maps. Test the bias on Gaussian maps with a known spectrum. Compare on survey-like masks, including ones with bright-star holes and many small gaps.

## What counts

Meets the target if all three lines pass on the held-out masks. Partial credit for an exact estimator at ℓ ≤ 1500, or for speed met with bias checked on a single mask type.
