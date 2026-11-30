---
id: gpu-landau-collision-operator-fast-exact
title: Fast GPU Landau collision operator that conserves what it should
short: A graphics-chip version of the collision rule that makes a plasma's particle speeds even out, checked to match the slow reference exactly.
field: plasma
tags:
- collision operator
- landau
- fokker-planck
- gpu
- kinetic
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Kinetic codes could use a full collision operator in every run, not a cheaper approximation chosen to save time.
target:
- metric: Collision rate and relaxation of the speed distribution vs a converged reference implementation on the benchmark grids, relative error
  goal: ≤ 1 %
- metric: Conservation of particle number, momentum and energy in the operator, relative error after one collision time
  goal: ≤ 10⁻⁸
- metric: Wall time for one operator evaluation on a 256 × 256 velocity grid, one H100 GPU
  goal: ≤ 5 ms
compute: One GPU for development and timing. Reference results come from a converged CPU implementation on a workstation.
starting_points:
- name: DREAM
  url: https://github.com/chalmersplasmatheory/DREAM
  note: Includes a Fokker-Planck collision treatment. Useful as a cross-check of the rate and the conservation properties.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Particles in a plasma keep bumping into each other. Each bump nudges their speeds, and over time the speeds spread into a shared shape. The rule for this, the collision operator, decides how fast it happens and whether the total particle number, momentum and energy stay fixed. Getting the operator right matters for every kinetic calculation.

The Landau form of the operator is the accurate one for fully ionized plasmas. It is an integral over pairs of speeds, which costs a lot on a grid. Many kinetic codes therefore use simpler approximations, which can be wrong for the speed tails that matter most in fusion and runaway studies.

The problem asks for a GPU implementation of the Landau operator that matches a converged reference, conserves the moments exactly to rounding, and runs fast on a standard velocity grid.

## Why it matters

Kinetic code developers need the operator inside every simulation, and the speed tails it controls set the heating and runaway rates. On day one, a group could switch its code to the full operator without a large cost increase, and check the tail results directly.

## The benchmark

Status: **needed**.

The reference is a converged CPU implementation of the Landau operator on benchmark velocity grids, with relaxation curves and moment changes. A second set of distributions and grid sizes is generated after the operator is frozen and held out. The harness compares relaxation rates and moment conservation on that set, and times one evaluation on one H100 at the fixed grid.

## What exists today

Landau operator implementations exist in several kinetic codes and in plasma research codes. They are accurate on the grids they were built for, and some have been ported to GPUs in part. Many production codes use approximate operators to save time, and the cost of the exact version on large grids is the main barrier.

## Where to start

Start with a Maxwellian test case and reproduce the reference relaxation. Then test a non-Maxwellian tail and check the moment conservation. Use the symmetry of the pair integral to halve the work, and profile the remaining hot spots. Check the result on a grid refinement sequence before the timing test. Report the conservation error at each grid size, not only the final value.

## What counts

An operator that meets the rate, conservation and timing targets on the held-out distributions meets the problem. Partial credit goes to a correct operator on a single grid size, or one that conserves moments but relaxes too slowly in the tail.
