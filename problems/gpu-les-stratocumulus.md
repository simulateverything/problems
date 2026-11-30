---
id: gpu-les-stratocumulus
title: A GPU model of the cloud-topped boundary layer
short: A faster simulator of the turbulent air under low sheets of cloud, so that many cases can be run to test boundary layer schemes.
field: climate
tags:
- large-eddy simulation
- stratocumulus
- gpu
- boundary layer
- turbulence
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could test boundary layer and low cloud schemes on dozens of cases, not one or two, in the same week.
target:
- metric: Liquid water path and cloud-top height after 6 simulated hours, against the reference model on the standard cases (relative error)
  goal: ≤ 5 %
- metric: Wall time for a 6-hour, 256 by 256 by 128 cell case, one H100 GPU
  goal: ≤ 15 min
- metric: Total water and energy budget error over 6 simulated hours, one H100 GPU
  goal: ≤ 10⁻⁶ relative
compute: A few GPU-months of development. Each validation case takes minutes on one GPU.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Stratocumulus are flat, low sheets of cloud that cover large parts of the oceans. They are cooled from the top by long-wave radiation and heated from below by the sea. The turbulence this drives is strong and fast, and it decides how much the cloud reflects sunlight.

Large-eddy simulations capture this turbulence in detail. They are the reference for boundary layer schemes. But they take days on a CPU cluster for a single case, so only a few are run. That limits the tests that scheme developers can afford.

This problem asks for a GPU version of a large-eddy model for stratocumulus. It should match a CPU reference on standard cases, conserve water and energy, and run a six-hour case in minutes.

## Why it matters

Boundary layer scheme developers would use it on day one to run many cases quickly. Cloud physicists would use it to test how well the cloud deck is represented before running a full climate model.

## The benchmark

Status: **needed**.

The reference is a CPU large-eddy model run on a set of standard stratocumulus cases, with different sea surface temperatures, subsidence rates and cloud amounts. A hidden set of cases, generated after the GPU code is frozen, is held back by the benchmark keepers. The harness reports the cloud errors, the budget errors and the wall time for one case on one H100 GPU.

## What exists today

Several open large-eddy models run on CPUs and are used widely for boundary layer studies. GPU versions exist in some codes, but few are complete or benchmarked against standard cases. Most model studies use a small set of cases because each one is costly to run.

## Where to start

Port the model in stages: the advection scheme first, then the sub-grid turbulence, then the radiation and microphysics. Check each stage against the CPU output for a short run. Use a single precision for the bulk, with double precision for the budgets. Keep fields in device memory and avoid copies in the time loop.

## What counts

Meets the target if all three lines pass on the hidden cases. Partial credit for a port that matches the reference on the standard cases and conserves the budgets, or one that is accurate but misses the time goal by up to three times.
