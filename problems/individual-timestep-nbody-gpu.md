---
id: individual-timestep-nbody-gpu
title: Individual time-steps for an N-body code on GPUs
short: A way to give each particle its own step size on a GPU, so fast-moving particles get small steps and slow ones are not held back.
field: cosmology
tags:
- n-body
- time-stepping
- gpu
- gravity
- load-balance
difficulty: 38
benchmark: needed
status: open
reviewed: false
unlocks: Dense regions of a box could be simulated accurately without slowing the whole run, which would make zoomed-in studies much cheaper.
target:
- metric: Wall time for a 10⁷-particle clustered box run to z = 0, one H100 GPU
  goal: ≤ 4 h
- metric: Halo mass function error vs a block-step reference code on the same initial conditions, mass range above 10¹² solar masses
  goal: ≤ 1%
- metric: Fraction of GPU time idle because of step synchronisation, measured over the run
  goal: ≤ 10%
compute: One GPU for the benchmark runs, plus a CPU node for the reference runs. Development needs many short test runs.
starting_points:
- name: AbacusSummit
  url: https://abacussummit.readthedocs.io
  note: Public documentation for a very large set of gravity-only simulations, a useful reference for halo statistics.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In a clustered box, particles in dense regions move fast and need small time steps. Particles in empty regions move slowly and could take much bigger steps. A single global step must be small enough for the fastest particle, so most of the work is wasted on slow ones.

Individual time-stepping gives each particle its own step, usually in powers of two. That saves work, but on a GPU it is hard to keep the device busy, because the active set changes from step to step. Small batches of active particles leave most of the chip idle, and moving data between steps costs time.

The ask: an individual time-step scheme that runs efficiently on a GPU, keeps halo statistics accurate, and cuts the wall time of a clustered box compared with a global step.

## Why it matters

Simulation groups that study small halos and their surroundings need high resolution in dense regions. On day one, a researcher would rerun a clustered box with this scheme and compare its halo catalog with a reference.

## The benchmark

Status: **needed**.

The reference is a block-step CPU code run on the same initial conditions with fixed seeds. The test set uses clustered boxes with seeds chosen after the code is frozen. The harness reports wall time on one H100 GPU, the halo mass function error above 10¹² solar masses, and the idle fraction of the GPU measured over the run.

## What exists today

Block time-stepping is used in several codes, and some have GPU versions. These codes run well on large clusters but lose efficiency when the active set is small. The best GPU versions are tuned for particular hardware, and their scaling with particle count and clustering is not widely documented. Users often pick a global step for simplicity and accept the extra cost.

## Where to start

Start with a CPU block-step scheme and check its halo statistics against a global-step run. Port the force kernel to the GPU for batches of active particles, and measure how efficiency changes with batch size. Try grouping particles by step size so that active sets stay large. Compare the cost of data movement against the cost of the force work. Record idle time at each step so that the bottleneck is visible.

## What counts

A solution meets the target when it reaches the wall time, halo mass function, and idle time lines together. Partial credit goes to a scheme that meets the halo mass function line on the CPU, or a GPU version that meets the idle time line on a smaller box.
