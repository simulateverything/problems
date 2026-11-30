---
id: fast-lte-spectrum-synthesis-survey
title: Fast spectrum synthesis for survey-scale abundance work
short: A quick way to compute the spectrum a star should produce, given its temperature, gravity and chemistry.
field: astrophysics
tags:
- spectrum-synthesis
- stellar-abundances
- survey
- radiative-transfer
- lte
difficulty: 26
benchmark: needed
status: open
reviewed: false
unlocks: Survey teams could fit stellar abundances to millions of spectra, because each model spectrum would cost milliseconds instead of minutes.
target:
- metric: Flux in continuum-normalised spectra vs a line-by-line reference code, same atmosphere, 400–700 nm
  goal: ≤ 0.5% RMS
- metric: Abundance recovered from synthetic spectra, bias vs input, solar-type stars
  goal: ≤ 0.05 dex
- metric: Time for one solar-type spectrum over 400–700 nm, one CPU core
  goal: ≤ 0.1 s
compute: Spectrum synthesis runs on a CPU core per star. Building a line list and precomputed opacity grids takes a few CPU-days on a cluster.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A stellar spectrum is a dense set of absorption lines on top of a continuum. The line strengths depend on temperature, pressure, and how many atoms of each element are present. Measuring abundances means comparing an observed spectrum with a model that is computed for the same star. Modern surveys observe millions of spectra, so the model has to be fast. Standard codes compute each line in full, which is accurate but slow at survey scale. The task is to build a spectrum synthesis engine that assumes local thermodynamic equilibrium, uses a precomputed opacity grid and a compact line list, and reproduces a line-by-line reference to a tight tolerance. Its abundance results must not drift from the reference when applied to real survey-like spectra.

## Why it matters

Galactic archaeology groups use abundances of many elements to date stars and to trace how the Milky Way was assembled. A fast synthesis step makes it practical to fit the full survey rather than a subsample.

## The benchmark

Status: **needed**.

The reference is a line-by-line calculation on a set of model atmospheres covering the survey parameter space, computed with the same line list. Test atmospheres are chosen after the engine is frozen and include stars not used to build the opacity grid. The harness reports RMS flux error against the reference, the abundance bias recovered from synthetic spectra with added noise, and the time for one spectrum on one CPU core.

## What exists today

Several widely used codes synthesise spectra in local thermodynamic equilibrium with precomputed opacities, and they are accurate to better than a percent in the continuum-normalised flux for many stars. Their speed depends on the number of lines included and the spectral window. Few report abundance bias systematically across the survey parameter space.

## Where to start

Start with a single solar-type model and a short wavelength window of 50 nm. Build the line list and compute the opacity at a few abundances. Compare the synthetic flux with the reference line by line, and measure how much each line contributes to the error. Then cover the full window and the full parameter grid. Only add lines that improve the match.

## What counts

Meeting the target means matching the reference flux to 0.5% RMS, abundance bias under 0.05 dex, and 0.1 second per spectrum on one CPU core. Partial credit goes to an engine that matches the flux for solar-type stars only, or one that meets the speed target over a narrower window.
