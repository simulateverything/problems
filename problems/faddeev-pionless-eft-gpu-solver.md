---
id: faddeev-pionless-eft-gpu-solver
title: Faddeev solver for pionless EFT on GPUs
short: A GPU code that solves the three- and four-nucleon problem in a simplified nuclear force theory, to high precision.
field: nuclear
tags:
- faddeev
- pionless-eft
- few-body
- gpu
- nuclear-forces
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Few-body benchmarks could be recomputed quickly for many force choices, which makes it cheap to test the theory and to calibrate few-body inputs.
target:
- metric: Triton binding energy vs. a converged reference solution, same contact interaction
  goal: ≤ 0.1% relative
- metric: Wall time for the four-nucleon bound state at one fixed interaction, one H100 GPU
  goal: ≤ 10 min
- metric: 'Test: results for three and four nucleons reproduce a published benchmark table'
  goal: Pass
compute: Large linear-algebra problems in momentum space for a few nucleons. Needs one GPU and a reference solution.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Pionless effective field theory describes few-nucleon systems using only contact forces, which makes it simple and systematic. The equations for three and four nucleons are integral equations that must be solved in momentum space with many points. Accurate solutions are standard for three nucleons, but the four-nucleon problem and the continuum states are much more costly. The problem asks for a GPU solver for the three- and four-nucleon bound and scattering problems, which reproduces published reference values and runs far faster than CPU codes. It should accept new contact interactions and report which quantities are converged.

## Why it matters

Few-body theorists use these solutions to calibrate contact interactions and to test approximate methods. On day one, a user sets up a new contact interaction and gets the bound-state energies and the convergence report.

## The benchmark

Status: **needed**.

Reference values are published few-nucleon solutions for the same contact interaction, from converged codes. The benchmark fixes a set of interactions before the freeze, and a held-out set of interaction parameters, chosen by the benchmark keepers after the freeze, is used for the final check. The harness compares the energies with the reference, reports convergence in the mesh size, and times the four-nucleon run on one H100 GPU.

## What exists today

Converged solutions for three nucleons and for some four-nucleon problems exist in the literature, and they are the standard tests for few-body methods. The codes that produce them are mostly CPU-based and not packaged for general use. Their accuracy is high, but scans over many interactions are slow. A GPU solver with a clear convergence report is not widely available.

## Where to start

Start with the three-nucleon bound state for one contact interaction, and reproduce a published energy with a modest momentum mesh. Check the convergence as the mesh is refined. Port the matrix-vector products to the GPU and confirm they agree with the CPU results. Then extend to four nucleons, using the same mesh logic. Add a convergence report that lists the mesh sizes and the change in each quantity.

## What counts

The target is met when the triton binding energy is within 0.1% of the reference, the four-nucleon run fits the time limit on one H100, and the published table is reproduced. Partial credit goes to the three-nucleon results alone, or to a GPU speed-up that matches the CPU code.
