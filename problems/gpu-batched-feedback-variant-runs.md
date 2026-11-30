---
id: gpu-batched-feedback-variant-runs
title: A GPU code that runs many feedback variants at once
short: A way to run many versions of a simulation with different black hole settings in one batch on a graphics card, so the cost of a sweep is shared.
field: cosmology
tags:
- gpu
- ensemble
- agn-feedback
- batching
- simulation
difficulty: 71
benchmark: needed
status: open
reviewed: false
unlocks: A feedback sweep that now takes a cluster could run on one GPU node, which would let small groups explore feedback in detail.
target:
- metric: Gas fraction and stellar mass of each variant vs the same variant run alone in a validated code, measured on one H100 GPU
  goal: ≤ 1% difference
- metric: Wall time for 16 feedback variants of a 50 Mpc box to z = 0, one node with 8 H100 GPUs
  goal: ≤ 1.5 times the time of one variant
- metric: Results for the same variant identical across batch sizes, pass/fail
  goal: 'pass: identical to floating-point tolerance'
compute: One GPU node for each sweep. The validation runs use a CPU cluster.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Exploring black hole feedback means running the same box with many different settings. Each run is expensive, so most groups only try a handful. The runs share the same initial conditions, and much of the work in each step is the same across runs.

Batching the runs on a GPU would share that work, but each variant evolves on its own. The memory, the data movement and the time steps must be kept separate, and a bug in one variant must not leak into the others. Each variant's answer must match what it would give if run alone.

The ask: a GPU code that runs at least 16 feedback variants of a 50 Mpc box in one batch, with each variant matching a standalone run and a total time close to one run.

## Why it matters

Feedback studies need many variants to see how the outcome depends on each setting. On day one, a team would run a sweep of 16 settings in one batch and see which ones change the gas content of galaxies.

## The benchmark

Status: **needed**.

The reference is a validated CPU code run on each variant alone, using the same initial conditions and seeds chosen after the code is frozen. The harness reports the gas fraction and stellar mass differences per variant, the wall time for 16 variants on one node with 8 H100 GPUs, and whether results are identical across batch sizes.

## What exists today

Large simulations are run as individual jobs or on large clusters, and parameter sweeps are usually done with many separate runs. Batched runs exist in some research codes for small problems. Batching for full cosmological boxes on GPUs is less common, and the cost sharing between variants is not widely reported.

## Where to start

Begin with one variant on a GPU and check its output against the CPU code. Add a second variant in the same batch, and confirm that its results match a standalone run. Increase the batch size in steps, and measure how the time per variant changes. Find the memory limit and what happens at it. Once the batch is stable, run the full set of 16 settings and compare each one.

## What counts

A solution meets the target when the per-variant difference, the batch time and the identical-results check are all met. Partial credit goes to a code that meets the per-variant line for a batch of four, or one that meets the batch time line with a looser match.
