---
id: fast-semi-numerical-reionization-maps
title: Fast semi-numerical maps of the epoch of reionization
short: A quick method that paints maps of which regions of the early universe were ionized, accurate enough to predict 21-cm and CMB signals.
field: cosmology
tags:
- reionization
- semi-numerical
- 21-cm
- ionization-maps
- cosmology
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Reionization studies could scan many models over large volumes on a laptop-sized budget, which makes them a routine part of 21-cm analyses.
target:
- metric: Ionized fraction as a function of redshift and the ionized-region size distribution, max relative difference against a full radiative transfer reference, 10 model variants
  goal: ≤ 5%
- metric: 21-cm power spectrum at k ≤ 1 Mpc⁻¹ from the maps, max relative difference against the reference, same models
  goal: ≤ 10%
- metric: Wall time for one box of several hundred Mpc at 512³ cells, one 64-core CPU node
  goal: ≤ 10 min
compute: CPU work, with a full radiative transfer reference for training and tests. A few months of work for a strong engineer.
starting_points:
- name: 21cmFAST
  url: https://github.com/21cmfast/21cmFAST
  note: A widely used semi-numerical reionization code, a natural starting point and comparison.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The epoch of reionization is when the first stars and galaxies turned the neutral gas between them into plasma. Its timing and the shape of the ionized regions set the signals that future 21-cm radio experiments will measure, and they also affect the CMB polarization.

Full radiative transfer follows the ionizing photons through the gas, which is accurate but costly on large volumes. Semi-numerical methods instead place ionized regions on a grid, using a rule that links the number of ionizing photons to the density field. They are much faster, but their rule has to be calibrated, and errors in the shape of the ionized regions carry into the 21-cm power spectrum.

The problem asks for a semi-numerical method that makes maps of the ionized fraction over large volumes, with the region sizes and the 21-cm power spectrum matching a full radiative transfer reference.

## Why it matters

Researchers planning 21-cm experiments would use it on day one to predict the signal over many models. Its speed makes it possible to explore how the signal changes with the source properties.

## The benchmark

Status: **needed**.

Reference maps come from a full radiative transfer code run on boxes of several hundred Mpc for 10 model variants, fixed before freezing. A held-out set of model variants is chosen by the benchmark keepers after freezing, with source properties outside the training set. The harness compares the ionized fraction, the region-size distribution and the 21-cm power spectrum, and times one box on one 64-core CPU node.

## What exists today

Semi-numerical codes such as 21cmFAST are used widely to make reionization maps and 21-cm predictions. They are fast and give good agreement with radiative transfer for the large-scale ionized fraction. Their agreement for the detailed size distribution and for models with strong sources of soft ionizing photons is less well tested. A method with checked accuracy across a broad model range is not yet standard.

## Where to start

Start with the ionized-fraction calibration of a semi-numerical code against one full radiative transfer run. Compare the region-size distribution and the 21-cm power spectrum for that model. Then add model variants with different source properties, and check the calibrated rule on the held-out set. Revise the rule where the size distribution disagrees.

## What counts

Meets the target if all three lines pass on the held-out variants. Partial credit for the ionized fraction line met with the power spectrum line missed, or for the method accurate for one source model only.
