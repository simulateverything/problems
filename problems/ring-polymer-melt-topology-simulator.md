---
id: ring-polymer-melt-topology-simulator
title: Simulator for ring polymer melts and their unusual flow
short: A simulation method for melts of closed-loop polymers, which flow differently from ordinary chains because they have no ends.
field: soft-matter
tags:
- ring polymers
- topology
- polymer melt
- molecular dynamics
- viscosity
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Materials scientists could predict flow in ring-polymer melts, such as those made by some cyclic-polymer routes, before synthesis.
target:
- metric: Zero-shear viscosity of ring melts against a reference run of the same model, for three ring lengths
  goal: ≤ 15 % deviation
- metric: Ring size distribution and ring-threading statistics against a reference run, for held-out ring lengths
  goal: ≤ 5 % deviation
- metric: Wall time to reach equilibrium for a ring melt of 200 rings of 100 beads, one H100 GPU
  goal: ≤ 12 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: Each ring melt needs several GPU-days to equilibrate. Reference data for the test set takes a cluster for a week.
starting_points:
- name: HOOMD-blue
  url: https://github.com/glotzerlab/hoomd-blue
  note: A GPU bead-spring engine that can be extended to closed-loop chains.
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Standard reference code for ring and linear bead-spring melts.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A ring polymer has no ends. Its chains cannot slip out of tangles the way linear chains do, so a melt of rings flows in a different way. Ring melts can be stiffer and slower than linear melts of the same length, and the reason lies in how rings thread through each other. Modelling this is an open problem in polymer physics.

In simulation, rings need special care. Standard equilibration moves can break the ring, and a melt that looks equilibrated may still hold a slow memory of its starting topology. The spread in ring sizes matters too, as small rings behave differently from large ones.

The task is a simulator that equilibrates ring melts without breaking rings and gives viscosity and threading statistics that match a validated reference. It must preserve ring topology and reach equilibrium in hours on one GPU.

## Why it matters

Researchers working on cyclic polymers want to know how flow changes when chain ends are removed. On day one, a validated simulator lets them test whether a ring design will flow better or worse than a linear analogue.

## The benchmark

Status: **needed**.

The reference is long, carefully equilibrated runs of bead-spring ring melts, generated with a public code. The held-out part is a set of ring lengths that are not used while developing the method. The harness checks viscosity and ring-threading statistics against the reference, and measures time to equilibrium on one H100 GPU.

## What exists today

Ring melts have been simulated with bead-spring models in several studies, and they show the slower flow qualitatively. Topology preservation during equilibration is handled case by case. Quantitative checks across ring lengths, and runs long enough to rule out memory of the start state, are less common.

## Where to start

Build a ring melt with a fixed ring length and check that every ring stays closed through the run. Measure the viscosity and threading statistics after a long equilibration. Compare with the reference for one ring length. Then test a longer ring, and check that the result does not depend on the starting topology. Finally, test a held-out length.

## What counts

A simulator meets the target if it passes the viscosity, topology and time-to-equilibrium lines on held-out ring lengths. Partial credit goes to a simulator that preserves ring topology and matches the reference for one ring length.
