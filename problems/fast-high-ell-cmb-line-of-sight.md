---
id: fast-high-ell-cmb-line-of-sight
title: Fast line-of-sight integration for high-ℓ CMB spectra
short: A way to compute the high-multipole CMB spectrum from the same physics much faster, while staying accurate at the level of current measurements.
field: cosmology
tags:
- cmb
- line-of-sight
- bessel-functions
- boltzmann
- spectra
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Fits to high-resolution CMB data, which need many spectra, would run faster, and small-scale CMB and lensing analyses could test more models per day.
target:
- metric: Max relative difference in C_ℓ^TT, C_ℓ^EE and the lensing potential spectrum for 500 ≤ ℓ ≤ 5000 against a full line-of-sight reference, ΛCDM models
  goal: ≤ 0.1%
- metric: Wall time for spectra up to ℓ = 5000 as a fraction of the full reference, same model, one 64-core CPU node
  goal: ≤ 0.3
- metric: Position of the acoustic peaks in C_ℓ^TT compared with the reference, absolute difference in multipole units
  goal: ≤ 0.5
compute: CPU work with a reference Boltzmann code. A few months of engineering and tuning.
starting_points:
- name: CLASS
  url: https://github.com/lesgourg/class_public
  note: Its line-of-sight module is the reference to compare against.
- name: CAMB
  url: https://github.com/cmbant/CAMB
  note: A second reference implementation of the same integral.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The cosmic microwave background (CMB) is light from about 380,000 years after the Big Bang. Its power spectrum, the C_ℓ values, describes how the brightness varies with angular size on the sky. Computing it means adding up contributions from every point along the line of sight, each weighted by a Bessel function. At high multipole ℓ the Bessel functions oscillate quickly, so the sum needs very many samples in the time and wavenumber grids.

Solvers handle this with dense sampling and careful interpolation. That works, but at high ℓ it takes a large share of the run time, and it sets how many models a fit can check.

The problem asks for a line-of-sight method that needs fewer samples, for example through adaptive sampling of the source function, better Bessel interpolation, or an exact treatment of the fast-oscillating part. It must match a full reference at high ℓ, not only at the acoustic peaks.

## Why it matters

Teams fitting high-resolution CMB data and cosmologists doing lensing studies would use it on day one. Each analysis runs many spectra, and a faster high-ℓ route cuts the cost of every step while keeping the published answers.

## The benchmark

Status: **needed**.

The reference is a full line-of-sight calculation from CLASS or CAMB at tight sampling, on ΛCDM models and a few standard extensions drawn before freezing. The held-out set is drawn after freezing by the benchmark keepers and includes parameter values not seen during tuning. The harness compares C_ℓ^TT, C_ℓ^EE and the lensing spectrum over 500 ≤ ℓ ≤ 5000, and the peak positions. Timings are measured on one 64-core CPU node.

## What exists today

CLASS and CAMB both compute high-ℓ spectra by line-of-sight integration with dense sampling and interpolation. They are accurate and widely trusted, but the high-ℓ part is a large share of the cost in many runs. Lensing and high-ℓ spectra are often produced by separate approximations, such as the Limber approximation, which is accurate only at high ℓ and needs its own checks. A single method that is fast, accurate over the full ℓ range and general enough for extensions is not yet standard.

## Where to start

Start by timing the parts of the CAMB or CLASS line-of-sight code to see where the samples are spent. Try adaptive sampling of the source function, with more points near the visibility peak. Test a recurrence or Chebyshev interpolation of the Bessel functions. Compare against the reference at ℓ = 500, 1000, 2000 and 5000 before running the full range. Combine with a Limber switch only where its measured error is small.

## What counts

Meets the target if all three lines pass. Partial credit for accuracy up to ℓ = 2500 with a speed-up, or for an accurate lensing spectrum alone.
