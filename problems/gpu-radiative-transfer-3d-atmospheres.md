---
id: gpu-radiative-transfer-3d-atmospheres
title: GPU radiative transfer for three-dimensional stellar surfaces
short: A fast way to compute light leaving the bumpy, moving surface of a star, using a 3D model of it.
field: astrophysics
tags:
- radiative-transfer
- 3d-atmospheres
- gpu
- stellar-surfaces
- convection
difficulty: 74
benchmark: needed
status: open
reviewed: false
unlocks: Abundances and temperatures could be read from 3D surface models directly, because the light from a full 3D surface could be computed for every simulation snapshot.
target:
- metric: Emergent intensity over a 3D snapshot vs a reference transfer code on the same snapshot, 400–700 nm
  goal: ≤ 1% RMS
- metric: Wall time for one snapshot of 200³ cells over 400–700 nm, one H100 GPU
  goal: ≤ 5 min
- metric: Abundance from a solar line fitted with 3D vs the reference transfer, bias
  goal: ≤ 0.02 dex
compute: Each snapshot takes one GPU for minutes. A library of snapshots for one star takes a GPU node for a few days.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Three-dimensional simulations of a star's surface show granules, rising and falling gas, and temperature contrasts that a one-dimensional model cannot. Light from these surfaces has to be computed in three dimensions, along many directions and wavelengths, and the line opacities vary across the surface. This transfer is the costly part of 3D analysis. Current codes can handle a few snapshots, but a library of snapshots at many wavelengths is out of reach. The task is to write a radiative transfer solver on the GPU that computes emergent intensity from a 3D snapshot with line opacities, matches a reference code, and runs fast enough to process a full simulation series.

## Why it matters

Abundance studies of the Sun and of other stars use 3D surface models to correct the lines. A fast transfer code lets those corrections be applied to whole series of spectra, and not only to a few.

## The benchmark

Status: **needed**.

The reference is a established three-dimensional transfer code run on the same snapshots with the same opacities, at higher angular resolution. Held-out snapshots from a simulation run after the solver is frozen form the test set. The harness reports the intensity error, the abundance bias for a set of solar lines, and wall time for one snapshot on an H100.

## What exists today

Three-dimensional transfer codes exist and are accurate, but they run on CPU clusters and take hours to days per snapshot at full wavelength resolution. Corrections are typically applied to a few lines at a time. GPU-based transfer for 3D surfaces is at an early stage, and few have been checked against reference codes across many lines.

## Where to start

Begin with a single snapshot at one wavelength with continuous opacity. Write a short-characteristics solver on the GPU and check it against a reference at a few lines. Add the line opacity table and then the full wavelength range. Measure the abundance bias on the Sun before adding more stars.

## What counts

Meeting the target means matching the reference intensity to 1% RMS, with one snapshot in five minutes on one H100, and abundance bias under 0.02 dex. Partial credit goes to a solver that meets the intensity target at a single wavelength, or one that is accurate but takes more than an hour per snapshot.
