---
id: neural-spectrum-emulator-with-uncertainty
title: Neural emulator for stellar spectra with error bars
short: A learned model that produces a star's spectrum from its parameters, and flags when it is unreliable.
field: astrophysics
tags:
- spectrum-emulator
- machine-learning
- stellar-spectra
- uncertainty
- surrogate-model
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: Spectral fitting could run on the full survey in minutes, with error bars that say when the emulator should not be trusted.
target:
- metric: Flux error vs a reference synthesis code, held-out stars, 400–700 nm
  goal: ≤ 1% RMS
- metric: Fraction of held-out spectra where the stated uncertainty covers the true error
  goal: ≥ 90%
- metric: Time for one spectrum, one laptop CPU
  goal: ≤ 1 ms
compute: Generating training spectra takes a CPU cluster for a few days. Training takes one GPU for a day. Inference runs on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A stellar spectrum depends smoothly on temperature, gravity, metallicity and the abundances of a few elements. Computing one spectrum with a full synthesis code takes seconds to minutes. Fitting a survey needs many spectra per star, so this cost adds up. An emulator learns the mapping from parameters to spectrum from a set of computed spectra, and then returns a spectrum in a fraction of a millisecond. The difficulty is not speed but reliability: the emulator must know where its training range ends, and must give an honest uncertainty. The task is to build and test an emulator that meets a flux accuracy target and reports error bars that cover the true error.

## Why it matters

Survey pipelines fit many parameters at once, and each fit calls the spectrum model thousands of times. A reliable emulator makes that fit possible without a cluster, and the error bars tell the pipeline where to distrust the result.

## The benchmark

Status: **needed**.

Training spectra are computed with a reference synthesis code on a parameter grid. Held-out stars are drawn from a different random design after the emulator is frozen, and some lie outside the training range. The harness reports flux error against the reference, the coverage of the stated uncertainty, and inference time on one laptop CPU.

## What exists today

Emulators for stellar spectra have been trained on single grids of model atmospheres and synthesis codes, and they reach a percent-level flux error inside the training range. Their uncertainties are often not calibrated, and their behaviour outside the grid is seldom reported. Several groups have published fitted emulators for specific surveys.

## Where to start

Begin with a narrow optical window and a grid of solar-metallicity dwarfs. Reduce the spectrum with a principal component basis, fit a small network to the coefficients, and check the flux error at held-out points. Add an ensemble for uncertainty and test its coverage. Expand the parameter range and the window only after the narrow case passes.

## What counts

Meeting the target means a flux error of 1% RMS on held-out stars, with uncertainty that covers the true error for 90% of spectra, at one millisecond per spectrum on a laptop CPU. Partial credit goes to an emulator that meets the flux target inside the training range, without the uncertainty test.
