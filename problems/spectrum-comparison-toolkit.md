---
id: spectrum-comparison-toolkit
title: A toolkit for comparing simulated and measured spectra fairly
short: An open toolkit that compares simulated and measured spectra with the same resolution, background and energy alignment, and reports how well they agree.
field: quantum-matter
tags:
- spectra
- comparison
- resolution
- background
- fitting
difficulty: 15
benchmark: needed
status: open
reviewed: false
unlocks: Theory and experiment papers could report agreement in one consistent way, instead of by eye.
target:
- metric: Recovered peak positions from synthetic spectra with known resolution and background, absolute error
  goal: ≤ 1 % of the peak spacing
- metric: Agreement score against known answers on 50 synthetic pairs, correct ranking of the better model
  goal: ≥ 95 % of pairs
- metric: Run time for a batch of 100 spectra pairs, one 8-core laptop CPU
  goal: ≤ 2 min
compute: Convolution, alignment and fitting of one-dimensional spectra. A laptop is enough.
starting_points:
- name: SciPy
  url: https://scipy.org
  note: Standard open Python tools for convolution, fitting and alignment.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A simulated spectrum and a measured one are rarely comparable as they stand. The measurement has instrument resolution, a background, and an energy offset, and the simulation may be on a different grid. Comparing them by eye, or with a simple overlay, can favour the wrong model.

The task is a toolkit that takes a simulated spectrum and a measured one, applies the instrument resolution and background as options, aligns the energy scale, and returns a score that says how well the two agree. It should also say which of two models the data favour.

The toolkit is simple to write, but its value lies in a common, documented treatment that others can reuse.

## Why it matters

Groups that test spectral models against measured data need a common way to compare them. A shared toolkit makes results easier to check, and makes it clear when a difference is within the errors.

## The benchmark

Status: **needed**.

Reference data come from synthetic spectra with known resolution, background and offset, and from a set of published pairs of simulated and measured spectra with the authors' conclusions. The benchmark uses synthetic settings fixed after the toolkit is frozen, and a second set of published pairs held back for the final check. The harness reports the recovered peak positions, the model ranking agreement, and the batch run time.

## What exists today

Comparisons are usually made with custom scripts and by eye. Some fitting packages can convolve and align spectra, but few provide a documented score for model comparison. A shared, tested toolkit is not common.

## Where to start

- Build synthetic spectra with known resolution and offset, and recover the offset.
- Add a background model and a score for agreement.
- Test the ranking of two models on synthetic pairs.
- Apply the toolkit to published pairs and report the results.

## What counts

Meeting the recovery and ranking targets earns full credit. A toolkit that recovers offsets and peak positions on synthetic spectra earns partial credit.
