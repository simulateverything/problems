---
id: adaptive-mesh-gravity-multi-gpu
title: An adaptive-mesh gravity solver for multi-GPU nodes
short: A gravity solver that uses finer grid cells only where matter is dense, and spreads that work across several graphics cards in one machine.
field: cosmology
tags:
- adaptive-mesh
- gravity
- multi-gpu
- amr
- n-body
difficulty: 52
benchmark: needed
status: open
reviewed: false
unlocks: Dense regions of a box could be resolved on a single multi-GPU node, which would let small groups run zoomed studies without a cluster.
target:
- metric: Gravitational force error vs a uniform fine-grid reference on the same cells, cells with density above 100× the mean
  goal: ≤ 2%
- metric: Wall time for a 512³ root grid with three refinement levels, one node with 8 H100 GPUs
  goal: ≤ 30 min
- metric: Parallel efficiency when going from 1 to 8 GPUs on the same problem
  goal: ≥ 70%
- metric: Halo density profile vs a particle-based reference, inside 0.1 times the virial radius
  goal: ≤ 3% difference
compute: A multi-GPU node for each test, and a reference uniform-grid run on a larger allocation. Development needs repeated scaling tests.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A uniform grid for gravity has the same cell size everywhere. In a clustered box, most cells are nearly empty and a few are very dense. Using a fine grid everywhere wastes memory and time. Adaptive mesh refinement (AMR) splits only the dense cells into smaller ones, so the resolution follows the matter.

AMR is hard to run well on several GPUs. Cells at different levels must exchange data at their borders, the load changes as the structure grows, and the solver for each level must stay correct at the boundaries. Small errors at these borders can show up as artificial structure in halos.

The ask: an AMR gravity solver that runs on eight GPUs in one node, keeps force errors small in dense regions, and scales well as GPUs are added.

## Why it matters

Groups studying the inner structure of galaxy clusters and halos need resolution in a small region of a large box. On day one, a researcher would set up a zoomed run around one halo and compare its profile with a particle run.

## The benchmark

Status: **needed**.

The reference is a uniform fine-grid run on the same cells, computed on a larger allocation. Test problems use fixed initial conditions with seeds chosen after the code is frozen. The harness reports force errors in dense cells, wall time on one node with 8 H100 GPUs, parallel efficiency from 1 to 8 GPUs, and the halo profile against a particle run.

## What exists today

Several AMR codes run on CPU clusters and have been used for many cosmological studies. Versions that use GPUs exist, but most are tuned for one machine and are harder to scale across many cards. Border errors between refinement levels are checked case by case, and long-term behaviour as halos form is not always well documented. Users often choose a uniform grid or a particle code instead.

## Where to start

Start with a single-GPU AMR solver and check force errors against a uniform fine-grid reference in dense cells. Add refinement levels one at a time, checking the borders for artifacts. Split the grid across GPUs with a simple decomposition, then measure how efficiency changes. Rebalance the load as the structure grows. Finally, compare a halo profile with a particle run to confirm that the refinement is not biasing the result.

## What counts

A solution meets the target when all four lines are met on the stated hardware. Partial credit goes to a single-GPU AMR solver that meets the force error line, or a multi-GPU version that meets the efficiency line on a smaller problem.
