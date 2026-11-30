---
id: gpu-ocean-surface-boundary-les
title: A GPU simulator of the ocean mixed layer
short: A fast simulator of the turbulent top layer of the ocean, so that many mixing schemes can be tested against it in one week.
field: climate
tags:
- large-eddy simulation
- ocean mixed layer
- gpu
- turbulence
- ocean surface
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Ocean mixing scheme developers could check their surface schemes against a turbulence-resolving reference on every change.
target:
- metric: Mixed layer depth and temperature after 3 simulated days, against the reference large-eddy model on the standard cases (relative error)
  goal: ≤ 3 %
- metric: Wall time for a 3-day, 512 by 512 by 256 cell case, one H100 GPU
  goal: ≤ 30 min
- metric: Heat and salt budget error over 3 simulated days (relative)
  goal: ≤ 10⁻⁶
compute: A few GPU-months of development. Each validation case takes under an hour on one GPU.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The top few hundred metres of the ocean are stirred by waves, wind and cooling at the surface. This mixed layer controls how much heat the ocean takes up and how fast the surface warms. Its turbulence occurs on scales of metres to tens of metres, far finer than any climate model grid.

Large-eddy simulations resolve this turbulence and are the reference for mixing schemes. They are costly, so most scheme studies use only a few cases. The gap limits how well schemes are tested across the range of winds, cooling and stratification.

This problem asks for a GPU version of an ocean large-eddy model for the mixed layer. It should match a reference model on standard cases, conserve heat and salt, and run a three-day case in under an hour on one graphics card.

## Why it matters

Ocean mixing scheme developers would use it on day one to test surface mixing across many cases. Climate and forecast modellers would use the results to set their surface mixing.

## The benchmark

Status: **needed**.

The reference is a CPU large-eddy model for the ocean mixed layer, run on standard cases with different winds, surface cooling and stratifications. A hidden set of cases, generated after the GPU code is frozen, is held back by the benchmark keepers. The harness reports the mixed layer error on the standard and hidden cases, the budget error and the wall time for a 3-day case on one H100 GPU.

## What exists today

Several open large-eddy models exist for the ocean boundary layer, and they run on CPUs. GPU versions are not common, and few are benchmarked on shared cases. Most mixing scheme tests use a small set of cases because each one takes significant compute.

## Where to start

Port the model in stages: the advection first, then the turbulence closure, then the surface forcing. Check each stage against the CPU output on a short run. Keep fields on the device and minimise transfers in the time loop. Use a fixed time step and check the budgets at every step.

## What counts

Meets the target if all three lines pass on the hidden cases. Partial credit for a port that matches the reference on standard cases and conserves the budgets, or one that is accurate but misses the time goal by up to three times.
