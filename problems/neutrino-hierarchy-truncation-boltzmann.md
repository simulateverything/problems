---
id: neutrino-hierarchy-truncation-boltzmann
title: Truncated neutrino hierarchies that stay accurate
short: A faster way to follow massive neutrinos inside a CMB code, checked against a code that keeps every term.
field: cosmology
tags:
- neutrinos
- boltzmann
- cmb
- approximation
- cosmology
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Neutrino-mass analyses could run many more model variants per day, because the slowest part of the solver would shrink without losing survey-level accuracy.
target:
- metric: Max relative difference in C_ℓ^TT and the matter power spectrum (k ≤ 1 h/Mpc) against the full-hierarchy reference, for Σm_ν from 0 to 0.6 eV, runs on one 64-core CPU node
  goal: ≤ 0.1%
- metric: Wall time as a fraction of the full-hierarchy reference, same model, one 64-core CPU node
  goal: ≤ 0.5
- metric: Neutrino density at redshifts 0 to 10 compared with the full hierarchy, max relative difference
  goal: ≤ 0.05%
compute: Mostly CPU work. Needs a full-hierarchy reference code and a validation set of several hundred models. Months of engineering for a strong team.
starting_points:
- name: CLASS
  url: https://github.com/lesgourg/class_public
  note: Keeps the full neutrino hierarchy, so it serves as the reference.
- name: CAMB
  url: https://github.com/cmbant/CAMB
  note: A second full-hierarchy solver for cross-checks.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Massive neutrinos are light particles that move fast enough to smooth out structure on small scales. In a Boltzmann solver they are described by a long chain of coupled equations, one for each angular moment of their momentum distribution. Keeping many terms makes the solver slow, and the neutrino part can dominate the run time when the neutrino mass is large.

Shorter chains, called truncations, are cheaper. They can leave errors that grow with time or with mass, and errors of a few tenths of a percent in the spectrum are enough to bias a neutrino-mass measurement when surveys reach their planned precision.

The problem asks for a truncation scheme, or a closure that stands in for the dropped terms, that keeps the neutrino and photon spectra at survey accuracy across the mass range. It must be checked on fresh models, not only on the ones it was tuned on.

## Why it matters

Survey analysts testing neutrino-mass limits run thousands of models per analysis. They would use a faster scheme on day one to scan mass and cosmology grids in less time, then confirm key results with the full code.

## The benchmark

Status: **needed**.

Reference answers come from a code that keeps the full hierarchy, such as CLASS at its tightest settings. Training models are drawn before freezing, covering Σm_ν from 0 to 0.6 eV and the usual ΛCDM ranges. The held-out set is drawn by the benchmark keepers after freezing and includes masses and redshift ranges not in the training set. The harness compares C_ℓ^TT, the matter power spectrum and the neutrino density, and times each model on one 64-core CPU node.

## What exists today

CLASS and CAMB both integrate the full neutrino hierarchy, with settings that trade speed for precision. Fluid-like and reduced treatments are used in practice and work for some analyses, but their errors grow for large masses and are not uniform across scales. A scheme that holds a tight accuracy target over the whole mass range is not yet standard.

## Where to start

Start by measuring which multipoles contribute most of the error at each redshift. Use the full hierarchy to build a reference table, then fit a closure for the dropped terms using the leading moments, with a correction that depends on the neutrino mass. Check the closure at the edges of the mass range first. Keep a switch that falls back to the full hierarchy when the closure's error estimate is large.

## What counts

Meets the target if all three lines pass on the held-out set. Partial credit for accurate truncation at Σm_ν ≤ 0.1 eV only, or for accuracy met with a speed-up below the target.
