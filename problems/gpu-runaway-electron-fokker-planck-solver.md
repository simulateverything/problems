---
id: gpu-runaway-electron-fokker-planck-solver
title: GPU Fokker-Planck solver for runaway electron beams
short: A graphics-chip solver that follows the speed distribution of the nearly light-speed electrons that can form after a disruption, and how they grow.
field: plasma
tags:
- runaway electrons
- fokker-planck
- gpu
- disruption
- kinetic
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Runaway beam growth could be checked for each mitigation plan in a design study, not only in a few expensive runs.
target:
- metric: Runaway current growth rate vs DREAM on the benchmark disruption case, relative difference
  goal: ≤ 5 %
- metric: Electron momentum distribution at the end of the run vs the reference, benchmark case, relative difference in the tail
  goal: ≤ 10 %
- metric: Wall time for one full runaway simulation, one H100 GPU
  goal: ≤ 1 h
compute: One H100 GPU for development and timing. Reference runs from a kinetic runaway code run on a CPU cluster.
starting_points:
- name: DREAM
  url: https://github.com/chalmersplasmatheory/DREAM
  note: An open kinetic code for runaway electrons. Provides the reference cases for the benchmark.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

During a disruption, the plasma's electric field can accelerate a small group of electrons to speeds close to the speed of light. These runaway electrons can grow into a beam by hitting other electrons and making more of them. The beam can carry a large current and damage the vessel when it hits the wall.

To simulate the beam, one has to follow how many electrons reach each speed, which is a kinetic problem with collisions, electric fields and the radiation that the fast electrons give off. The problem is stiff, and the fast electrons set the time step. Current kinetic codes do this on CPUs, and long runs are costly.

The problem asks for a GPU solver for the runaway electron distribution, which reproduces a reference kinetic code's beam growth and final distribution on a benchmark case.

## Why it matters

Disruption researchers need the runaway beam size to plan mitigation and vessel protection. On day one, a team could compare several mitigation plans in a day and choose the one that keeps the beam small.

## The benchmark

Status: **needed**.

The reference is a set of benchmark disruption cases run in an established kinetic runaway code, with the growth of the runaway current and the final momentum distribution. A second case with different electric field and density is generated after the solver is frozen and held out. The harness compares growth rates and distributions on both cases, and times one full run on one H100.

## What exists today

DREAM and similar kinetic codes are the established tools. They are well checked and used in several research groups. GPU versions and fast solvers for the momentum distribution exist in parts. Long runs with full collision and radiation physics are still costly, and comparisons across codes are limited to a small set of benchmark cases.

## Where to start

Start with the avalanche growth rate in a simple electric field and reproduce the reference. Then add the full collision operator and check the distribution tail. Use an implicit time stepping scheme, since the fast electrons set the time step. Profile the collision integrals, which usually dominate. Report the tail error separately from the current growth, since they can differ.

## What counts

A solver that meets the growth, distribution and timing targets on the held-out case meets the problem. Partial credit goes to a solver that matches the growth rate without the full collision operator, or one that matches the reference on the base case only.
