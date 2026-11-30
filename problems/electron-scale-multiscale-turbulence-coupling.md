---
id: electron-scale-multiscale-turbulence-coupling
title: Ion-scale and electron-scale turbulence in one simulation
short: A single fusion turbulence simulation that captures both the slow ion swirls and the much faster, smaller electron swirls, and their interaction.
field: plasma
tags:
- gyrokinetics
- multiscale
- electron turbulence
- tokamak
- heat flux
difficulty: 85
benchmark: needed
status: open
reviewed: false
unlocks: Electron heat loss could be predicted from first principles in a reactor design, not inferred from fitted coefficients.
target:
- metric: Electron heat flux vs a converged separate-scale reference (ion-scale and electron-scale runs), tokamak test case, relative difference
  goal: ≤ 20 %
- metric: Ion heat flux vs the same reference on the same case, relative difference
  goal: ≤ 10 %
- metric: Wall time for one coupled nonlinear case to steady state, one 8-GPU node
  goal: ≤ 5 days
compute: Many thousands of GPU-hours. Each coupled run resolves a wide range of spatial scales, so the cost is set by the smallest electron scale.
starting_points:
- name: GENE
  url: https://genecode.org
  note: Can run ion-scale and electron-scale problems. Provides separate-scale reference cases.
- name: GX
  url: https://bitbucket.org/gyrokinetics/gx
  note: GPU-native gyrokinetic code, useful for the electron-scale GPU work.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Turbulence in a fusion plasma happens at two very different sizes. Ion swirls are larger and slower. Electron swirls are much smaller and faster. Most codes treat them separately, and simply add the results. That shortcut can miss how the two interact, especially for electron heat loss, which often sets the temperature a reactor can reach.

Resolving both in one simulation needs a grid fine enough for the small scale over a domain big enough for the large one. The cost grows quickly, and it is not clear how many simulated steps are needed for the statistics to settle.

The problem asks for a method or code that runs both scales together, with the electron heat flux and the ion heat flux both checked against a trusted separate-scale result.

## Why it matters

Reactor design groups need electron heat loss to set the central temperature, and the electron channel is the one most often estimated with fitted rules. On day one, a designer could test whether those rules hold for a candidate shape.

## The benchmark

Status: **needed**.

The reference is a converged separate-scale calculation for a standard tokamak test case, with ion-scale and electron-scale runs combined by an agreed procedure. A second case, generated after the code is frozen, is held out. The harness compares the electron and ion heat fluxes on both cases and reports the time window used for averaging.

The timing test runs one coupled case on an 8-GPU node until the averages settle, and reports the wall time and the number of steps.

## What exists today

Separate-scale gyrokinetic calculations are routine, and combined ion-electron runs exist in some codes, but they are costly and have been checked on a small number of cases. How much the two scales change each other's heat flux depends on the geometry and the plasma settings, and the studies that address this are few. Expect the reference to be the hardest part to agree on.

## Where to start

Start with the separate-scale reference for the standard test case, and make sure you can reproduce it. Then couple the two scales on a coarse grid and check convergence as the grid is refined. Track the electron heat flux first, since it is the most sensitive channel. Use the same averaging window in both codes. Report when the coupled result differs from the separate-scale sum, and by how much.

## What counts

A code that meets the electron and ion accuracy targets on the held-out case meets the problem. Partial credit goes to a coupled run that matches the ion heat flux but not the electron heat flux, or to a run that matches the reference on the base case but has not been checked on a second case.
