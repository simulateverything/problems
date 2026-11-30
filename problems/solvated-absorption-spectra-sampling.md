---
id: solvated-absorption-spectra-sampling
title: Absorption colours of dyes in solution, from sampled solvent
short: Predicts the colour a dye absorbs when dissolved, by simulating the solvent around it instead of treating the liquid as a smooth background.
field: chemistry
tags:
- solvatochromism
- uv-vis
- qm-mm
- sampling
- absorption
difficulty: 48
benchmark: needed
status: open
reviewed: false
unlocks: Chemists could choose a solvent for a photochemical reaction or a dye, knowing in advance how far the colour will shift.
target:
- metric: Mean absolute error of the absorption maximum in solution vs measured values for held-out dyes in several solvents
  goal: ≤ 0.15 eV
- metric: Predicted vs measured shift of the absorption maximum between two solvents, sign and size, held-out pairs
  goal: Correct sign for ≥ 90% of pairs and ≤ 0.1 eV mean error
- metric: Wall time for one solvated absorption spectrum with about 500 solvent molecules, one 32-core CPU node
  goal: ≤ 2 days
compute: Needs many snapshots of a dye in a solvent box, each with an excited-state calculation on the dye and its nearest solvent shell. Several days of CPU time per dye is a realistic scale for a careful study.
starting_points:
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: Open-source molecular dynamics toolkit suited to sampling solvent boxes.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Solvent changes the colour of a dye. Polar solvents shift absorption bands, and specific hydrogen bonds can shift them further. Simple models that treat the solvent as a smooth continuum capture the trend for many dyes but miss the specific contacts that matter most in water and alcohols.

Explicit sampling is the more faithful route. It simulates many snapshots of the dye in a solvent box and computes excitations on each one. It is accurate in principle but slow, and its answer depends on how well the sampling converges and how large the quantum region is.

The task is to build a workflow that samples snapshots, computes excitations on the dye and its nearest solvent shell, averages the results, and predicts absorption maxima and solvent shifts with stated errors.

## Why it matters

Photochemists and dye designers choose solvents and molecules together. On day one they would use it to predict how a dye's colour changes between a lab solvent and a process solvent, and to avoid a costly surprise in a device or assay.

## The benchmark

Status: **needed**.

Reference data are measured absorption maxima in several solvents for dyes from the published photophysics literature and public spectral databases. Training and held-out dyes are kept apart, and the benchmark keepers hold out some solvent pairs. The harness reports the error on absolute maxima and the accuracy of solvent shifts on the stated hardware.

## What exists today

Implicit solvent models are cheap and give the right trend for many dyes, but they miss specific hydrogen bonding. Explicit sampling with QM/MM is accurate in principle, but it is slow, and results depend strongly on the sampling and on the size of the quantum region. Few open workflows put the whole chain together in one tool.

## Where to start

Start with one dye in water and in one organic solvent, where the shift is large and measured. Use a classical force field with a validated solvent model to generate snapshots, then recompute excitations on a few hundred of them. Test how the average converges with snapshot number. Then add more dyes and solvents. Keep the quantum region fixed across tests, so that changes can be traced back to the method.

## What counts

Meets the target if the error and shift lines both hold on held-out dyes and solvents on the stated hardware. Partial credit goes to a workflow that gets the sign of the shift right for most pairs, even if the error misses target.
