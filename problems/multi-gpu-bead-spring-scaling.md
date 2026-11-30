---
id: multi-gpu-bead-spring-scaling
title: Multi-GPU bead-spring polymer engine that scales to billions of beads
short: A simulation code that splits one big polymer system across many graphics cards, while giving the same physics as a single-card run.
field: soft-matter
tags:
- bead-spring
- gpu
- domain decomposition
- molecular dynamics
- parallel
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Polymer researchers could simulate systems large enough to see long-range structure in gels and melts, not just small boxes.
target:
- metric: Total energy and radius of gyration after 10⁴ steps against a single-GPU reference run, same seed
  goal: ≤ 10⁻⁶ relative difference
- metric: Parallel efficiency at 64 H100 GPUs, system of 10⁹ beads
  goal: ≥ 70 %
- metric: Wall time for 10⁹ beads for 10³ steps, 64 H100 GPUs
  goal: ≤ 60 min
- metric: Licence
  goal: OSI-approved, builds from source
compute: Tests need 64 GPUs for a few hours per run. Developers can debug on two GPUs and a small system first.
starting_points:
- name: HOOMD-blue
  url: https://github.com/glotzerlab/hoomd-blue
  note: A GPU particle code that already runs bead-spring models on single cards and is a base for scaling work.
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Its spatial domain decomposition is the standard example of how to split a particle system across processes.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A bead-spring model is a simple chain of linked beads that interact with a soft force. It is the usual model for polymer melts and gels, because it keeps the chain behaviour but drops the atomic detail. Large systems are needed to see effects that run over long distances, such as how a gel network stretches or how a polymer blend separates.

Splitting one simulation across many graphics cards is hard. Each card must hold part of the system, and chains that cross the boundary must still see each other. Done badly, the energy drifts or the results depend on how many cards you used.

The task is a code that runs a bead-spring model across many GPUs and gives the same result as one card. It must keep chains whole across the split, scale well as cards are added, and handle billions of beads.

## Why it matters

Groups studying gel network structure and large polymer blends use these runs to test theories of long-range order. On day one, a scaling code lets them run a full-sized system, instead of a small box that hides the effect they want to see.

## The benchmark

Status: **needed**.

The reference is a single-GPU run of the same model with the same random seed, which anyone can regenerate with the open reference code. The held-out part is a set of system shapes and bead counts that are not in the public tests. The harness compares energies and chain size with the reference run and measures parallel efficiency and wall time on 64 H100 GPUs.

## What exists today

HOOMD-blue and LAMMPS both run bead-spring models across several GPUs or nodes. Both are well tested for moderate system sizes. The gap is a validated code at billions of beads, with clear checks that the split does not change the physics.

## Where to start

First, run the single-GPU reference and save the seed and energy trace. Then split the box into a grid of domains, one per GPU, and move beads across boundaries using ghost copies. Check energy and chain size after a few steps against the reference, before measuring speed. Tune the neighbour list and the communication step for the bead count you care about. Only then test weak and strong scaling up to 64 cards.

## What counts

A code meets the target if it matches the reference, reaches the efficiency goal and finishes the wall-time test. Partial credit goes to a code that matches the reference on 8 GPUs, even if it does not reach 64.
