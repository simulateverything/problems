---
id: gpu-eam-molecular-dynamics-engine
title: A GPU engine for embedded-atom metal simulations
short: A fast graphics-card code that runs molecular dynamics for metals using the widely used embedded-atom potential form.
field: materials
tags:
- gpu
- embedded-atom
- molecular-dynamics
- metals
- performance
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Studies of plastic flow, crack growth or grain growth in metals, with millions of atoms, could run on one graphics card instead of waiting in a cluster queue.
target:
- metric: Maximum relative force difference from the LAMMPS EAM implementation, on 10,000 random configurations of Cu, Ni and Al alloys
  goal: ≤ 10⁻⁶
- metric: Relative difference in total energy from LAMMPS after a 10⁵-step constant-energy run of copper at 300 K
  goal: ≤ 10⁻⁴
- metric: Throughput for a 10⁶-atom copper box, embedded-atom potential, one H100 GPU
  goal: ≥ 10⁸ atom-steps per second
compute: A few weeks of engineering time with access to one GPU. Reference runs use a CPU node with LAMMPS, and each benchmark takes minutes.
starting_points:
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Its EAM implementation is the trusted reference, and its GPU and Kokkos packages show how the force loop can be ported.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Molecular dynamics moves atoms step by step, using the forces between them. For metals, a popular and fast choice is the embedded-atom method, a simple form in which each atom's energy depends on the density of neighbours around it. The method is old, but a modern run still needs billions of force evaluations, and many codes run it on CPUs.

This problem asks for a GPU engine that performs this calculation for a list of metal elements and alloys, read from a standard potential file. It must match a trusted CPU code to high precision, so that results do not depend on which machine ran them. Its speed should come from the graphics card, not from a loose approximation of the physics.

The main difficulty is memory layout and neighbour lists for systems with millions of atoms, while keeping the sums exact enough that long runs stay stable.

## Why it matters

Materials groups that study plasticity, fracture or grain growth in metals need runs with a million atoms or more over long times. On day one they would use the engine to run many such cases in parallel on a single machine, instead of waiting for shared cluster time.

## The benchmark

Status: **needed**.

The reference is LAMMPS with its standard EAM implementation on a CPU node, using the same potential files for pure copper, nickel and aluminium and their binary alloys. Forces are compared on 10,000 random configurations, and energies on a 10⁵-step constant-energy run. The final score uses held-out potential files and alloy compositions chosen after the code is frozen. Speed is measured on one H100 GPU for a 10⁶-atom copper box.

## What exists today

LAMMPS already supports EAM on CPUs and, through its GPU and Kokkos packages, on graphics cards, and it is the default reference for this work. Several other codes implement the same form. The gap is a compact, single-purpose engine that is easy to build, verify and run on one GPU for large metal systems, with exact agreement shown in tests. The benefit is mostly in speed and deployment on single cards, not in new physics.

## Where to start

Start from the EAM part of LAMMPS, reading its potential file parser and reference force routine. Write a single-element version first, in CUDA or a Python just-in-time compiler, and check it on random configurations. Then add the multi-element case, and finally neighbour lists tuned for dense boxes. Keep a test that compares every release against LAMMPS output. Use mixed precision only after the double-precision version passes.

## What counts

The solution meets the target if forces match LAMMPS to 10⁻⁶ on the held-out set and throughput reaches 10⁸ atom-steps per second on one H100 GPU. Partial credit goes to a single-element engine that matches LAMMPS, or to a multi-element engine that is correct but slower than the target.
