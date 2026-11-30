---
id: continuum-opacity-library-cool-stars
title: Continuum opacity library for cool star atmospheres
short: A fast, checked set of values for how much light the outer layers of cool stars absorb without spectral lines.
field: astrophysics
tags:
- opacity
- stellar-atmospheres
- negative-hydrogen
- continuum
- rate-tables
difficulty: 15
benchmark: needed
status: open
reviewed: false
unlocks: Atmosphere and spectrum codes could use one trusted continuum library, so that differences between models come from physics and not from different opacity choices.
target:
- metric: Continuum absorption coefficient vs a published high-precision calculation, 3000–10000 K, all wavelengths
  goal: ≤ 1% error
- metric: Time for 10⁷ opacity evaluations across the grid, one CPU core
  goal: ≤ 10 s
- metric: Smoothness of the derivative with respect to temperature at table edges, vs the reference
  goal: no jumps above 0.5%
compute: Building the table takes a few CPU-hours on a laptop. Evaluation is cheap enough to run inside any atmosphere code.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The light we see from a cool star comes from a thin layer where the gas becomes transparent. Atoms and ions absorb light at many wavelengths in smooth bands, and this continuous absorption sets how deep we can see. The main sources in cool stars are the negative hydrogen ion, free electrons interacting with atoms, and hydrogen bound-free transitions. Each has a published calculation, and each is used by several atmosphere codes, but the implementations differ in their details. The task is to build one continuum opacity library, checked against high-precision reference values over the full temperature and wavelength range of cool stars, and fast enough to be called in every layer of an atmosphere. The library should document where it is least accurate.

## Why it matters

Abundance analysis of cool stars and the modelling of their colours depend on the continuum opacity. A library that all groups share makes their results comparable, and makes differences between codes easier to trace.

## The benchmark

Status: **needed**.

The reference is a set of high-precision continuum calculations at a dense grid of temperature and wavelength, computed from the published physics of each source. A test grid chosen after the library is frozen, and a set of wavelengths not used in construction, form the held-out part. The harness reports the absorption error against the reference, the evaluation time for 10⁷ points on one CPU core, and the derivative smoothness at table boundaries.

## What exists today

Continuum opacities for cool stars are included in most atmosphere codes, and they agree with each other to a few percent in the main bands. Disagreements of several percent in the infrared and near the ionisation edges are known. Few open libraries document accuracy against a common reference across the full range.

## Where to start

Begin with the negative hydrogen ion, which dominates in the optical range of cool stars. Reproduce its published absorption against the reference at three temperatures. Add free-free absorption, then the bound-free edges of hydrogen and the metals. Build the table on a logarithmic temperature grid and interpolate in both temperature and wavelength. Check the error at every edge before adding the next source.

## What counts

Meeting the target means matching the reference absorption to within 1% over the full range, with 10⁷ evaluations in ten seconds on one CPU core. Partial credit goes to a library that meets the target for the negative hydrogen ion alone, or one that covers the full range but is accurate only in the optical.
