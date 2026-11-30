---
id: gpu-tight-binding-negf-nanoribbon-fet
title: GPU quantum transport solver for nanoribbon transistors
short: A fast open program that computes how electrons pass through a transistor channel only a few nanometres wide, using a simple atomic model.
field: electronics
tags:
- quantum-transport
- negf
- tight-binding
- gpu
- nanoribbon
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Device teams could sweep channel width, edge roughness and gate length in an afternoon, instead of waiting days for a closed commercial run.
target:
- metric: Transmission and drain current versus gate voltage, against a reference NEGF code on 30 test ribbons (maximum relative error)
  goal: ≤ 1 %
- metric: Wall time for one I-V curve of a 10 nm ribbon with 2 × 10⁵ atoms, one H100 GPU
  goal: ≤ 10 min
- metric: Wall time for one I-V curve of the same device, one 32-core CPU node
  goal: ≤ 2 h
- metric: 'Pass/fail: source code under an OSI-approved licence, builds from source, with a documented input format'
  goal: Pass
compute: A few GPU hours per device geometry for a full bias sweep. The first version needs only tight-binding parameters from the literature, so no first-principles calculation is required.
starting_points:
- name: Kwant
  url: https://github.com/kwant-project/kwant
  note: A Python package for quantum transport on tight-binding lattices, useful as a reference for correctness.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A transistor channel a few nanometres wide is so small that electrons behave as waves. Their flow depends on the exact shape of the channel, its edges and the atoms along it. The standard way to compute this is the non-equilibrium Green's function method, often shortened to NEGF. It builds the current from the states that connect the source and the drain.

This problem asks for an open, GPU-capable NEGF solver for nanoribbon transistors built on tight-binding models. A tight-binding model is a simple table of atomic couplings. It should take a device geometry, solve the transport equations self-consistently with the gate voltage, and return the current at each bias point. It should run on a single GPU and match a trusted reference code.

The hard part is speed without loss of accuracy. The recursive Green's function steps and the matrix inversions dominate the cost, and they map poorly onto GPUs at small block sizes. Good numerical choices matter more than new physics.

## Why it matters

Device researchers use this to test channel width, edge roughness and gate length before a fabrication run. A fast open solver lets a university group compare designs on day one, without a commercial licence.

## The benchmark

Status: **needed**.

Reference currents come from an established open NEGF code run on the same tight-binding models, on a 64-core CPU node. The test set holds 30 ribbons of different widths, edge types and gate lengths, and the solver never sees the reference outputs during development. Two of the test devices are generated after the code is frozen, to avoid tuning to a known set.

The harness runs the full bias sweep on one H100 GPU and one 32-core CPU node, and reports the timing, the maximum relative error in current, and any convergence failures of the self-consistent loop.

## What exists today

Several open NEGF codes exist for tight-binding devices, and Kwant is the best known. Most of them run on CPUs and scale across nodes, but none is tuned for a single GPU across a full bias sweep. Commercial suites are faster for large cases but are closed. Open codes can be accurate, but a new user often needs days to set up a realistic device and reach convergence in the self-consistent loop.

## Where to start

Begin with the recursive Green's function algorithm for block-tridiagonal Hamiltonians, and check it against Kwant on small ribbons before scaling up. Batch the energy points, since they are independent, so that a GPU has enough work. Store the lead self-energies once per energy and reuse them across the gate sweep. Profile the matrix inverses first, because they usually dominate. Write a small set of unit tests for known analytic transmissions, such as perfect transmission in a uniform wire, before adding disorder.

## What counts

A solver that meets the accuracy and single-GPU timing lines earns full credit. Partial credit goes to a correct CPU version that matches the reference, to a GPU version that is accurate but slower than the target, and to a documented benchmark harness.
