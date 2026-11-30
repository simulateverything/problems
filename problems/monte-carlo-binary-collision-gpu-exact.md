---
id: monte-carlo-binary-collision-gpu-exact
title: GPU binary collision Monte Carlo that matches the exact operator
short: A graphics-chip Monte Carlo code that follows pairs of particles as they collide, checked to match the exact collision rate and energy balance.
field: plasma
tags:
- monte carlo
- binary collisions
- gpu
- collision operator
- kinetic
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Collisional plasma studies could run particle-based collisions at scale, with a check against the exact theory at every step.
target:
- metric: Relaxation rate of the speed distribution vs the exact Landau operator on the benchmark cases, relative error
  goal: ≤ 2 %
- metric: Energy and momentum conservation over a full benchmark run, relative error
  goal: ≤ 10⁻⁶
- metric: Wall time for 10⁸ collision pairs, one H100 GPU
  goal: ≤ 10 s
compute: One GPU for development and timing. Reference rates come from an exact operator on a CPU.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Binary collision codes simulate the plasma as a large set of particles. In each time step, pairs of nearby particles are chosen at random and their velocities are changed according to a collision rule. Done correctly, the result matches the exact collision theory. Done wrongly, the speeds drift and the energy is not conserved.

The method is simple in principle, but the pair selection and the rule must be set so the rates match the theory for every speed range. On a GPU, the random pairing and the memory access need care, or the code runs slowly or gives biased results.

The problem asks for a GPU binary collision code whose relaxation rates match the exact operator and whose conservation is exact to a small tolerance, and that runs a large number of pairs in seconds.

## Why it matters

Kinetic code developers and collisional plasma researchers use particle collision codes as a check on continuum operators. On day one, a group could test its operator against this code on a standard case and see whether the rates agree.

## The benchmark

Status: **needed**.

The reference is the exact Landau operator relaxation rate on benchmark speed distributions, computed on a CPU. A second set of distributions is generated after the code is frozen and held out. The harness compares relaxation rates and checks energy and momentum conservation on that set, and times 10⁸ collision pairs on one H100.

## What exists today

Binary collision Monte Carlo codes are well established in plasma and gas dynamics research. Many are validated against the exact rates for standard cases. GPU versions exist in parts. Conservation and rate accuracy on the full range of speeds, including the tails, are checked case by case.

## Where to start

Start with a Maxwellian and reproduce its relaxation rate. Then add a non-Maxwellian tail and check the rate there. Use a random pairing scheme with the correct weighting, and check energy conservation at every step. Profile the pair selection, since that is where GPU time goes. Report the rate error as a function of speed, not only the average.

## What counts

A code that meets the rate, conservation and timing targets on the held-out distributions meets the problem. Partial credit goes to a correct code for a Maxwellian only, or one that is accurate on the bulk but drifts in the tail.
