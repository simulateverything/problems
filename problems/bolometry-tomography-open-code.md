---
id: bolometry-tomography-open-code
title: Open tomographic inversion for radiated power in tokamaks
short: An open code that reconstructs where a tokamak radiates its power from bolometer readings, checked on simulated and measured data.
field: plasma
tags:
- bolometry
- tomography
- radiated power
- tokamak
- inversion
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Radiated power maps could be produced for every shot in the same way, which makes impurity and edge radiation comparable across machines.
target:
- metric: Reconstructed radiated power vs known phantom emissivity, held-out phantoms
  goal: Within 10% RMS
- metric: Total radiated power vs published values for published discharges
  goal: Within stated errors for ≥ 90% of cases
- metric: Wall time for one shot's reconstruction on a 64 × 64 grid, one laptop CPU
  goal: ≤ 1 min
compute: A tomographic inversion on a fixed grid is light and runs on a laptop in seconds to minutes per time slice.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Bolometers measure the total power radiated from a tokamak along many lines of sight. From these readings, a tomographic inversion finds where the radiation comes from. Impurities and the plasma edge are the main sources, and their location matters for the energy balance.

The inversion is ill-posed: a few dozen lines of sight cannot pin down every detail of the emission. Methods therefore use regularization, and the choice of regularization can change the picture a lot. Many codes use choices that are not documented.

This problem asks for an open tomographic inversion for bolometer data. It must recover known phantom emission on held-out cases, report total power that agrees with published values, and run a shot in minutes on a laptop.

## Why it matters

Plasma edge and impurity teams need to know where power is radiated on each shot. On day one, a team would run the inversion on a set of its discharges and see whether the radiation moved to the edge before a disruption-like event.

## The benchmark

Status: **needed**.

Reference data are phantom emission patterns with known values, and total radiated powers published for public discharges. A held-out set of phantoms is generated with a fixed seed after the code is frozen, and each reconstruction is compared with the known pattern. The test includes phantoms with edge-peaked and core-peaked emission.

The harness reports reconstruction error, power agreement and wall time on one laptop CPU.

## What exists today

Bolometer tomography is standard on many tokamaks, with regularized inversions and in-house codes. Few open codes are documented against phantoms and published totals together. Honest status: the methods are established, but an open, documented inversion with checked totals is not yet common.

## Where to start

Set up a grid of basis functions and the line-of-sight matrix for a simple bolometer array. Use a regularized least-squares inversion with a smoothness prior, and check it on simple phantoms. Test on held-out phantoms with edge and core peaks, then compare the total power with the published values. Report how the reconstruction depends on the regularization weight.

## What counts

A code that meets the reconstruction and total-power targets on held-out cases, and runs a shot in a minute on one laptop, meets the goal. Partial credit goes to a code that meets the phantom target only.
