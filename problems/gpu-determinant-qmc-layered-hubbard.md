---
id: gpu-determinant-qmc-layered-hubbard
title: A GPU determinant quantum Monte Carlo code for layered lattices
short: A fast determinant Monte Carlo code for electrons on layered lattices, running on a graphics processor instead of a CPU cluster.
field: quantum-matter
tags:
- determinant-qmc
- gpu
- hubbard-model
- monte-carlo
- layered
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Groups could run sign-free Hubbard studies on bilayer and thin-film geometries in an afternoon, instead of queuing for cluster time.
target:
- metric: Double occupancy and kinetic energy on an 8×8×2 bilayer lattice, against a converged CPU determinant QMC result, absolute error
  goal: ≤ 0.002
- metric: Wall time for one 8×8×2 simulation to reach statistical error 0.1% on the energy, one H100 GPU
  goal: ≤ 2 h
- metric: Speed-up over the reference CPU code on the same job, one 32-core CPU node versus one H100 GPU
  goal: ≥ 10×
- metric: Licence
  goal: OSI-approved, builds from source
compute: One GPU for a few hours per parameter point. Test runs fit on a laptop with a small lattice.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Determinant quantum Monte Carlo is a stochastic method for lattice electrons. It samples auxiliary fields and turns each sample into a determinant, which is cheap to evaluate. For many Hubbard-type models at half filling, the sign of that determinant is positive, so the method gives exact answers up to statistical noise.

The cost is set by repeated matrix updates. Those updates are small and frequent, so the work does not map cleanly onto a graphics processor. Many CPU codes are therefore limited to modest lattices and long queues.

The task is to port a determinant QMC code to a GPU, keeping its results identical within the statistical error. It must run a bilayer Hubbard lattice at a useful size and beat the CPU reference by a large factor.

## Why it matters

Condensed-matter researchers studying layered and thin-film Hubbard models would use it on day one to get reliable energies and double occupancies in a short run, and then to test a new layer design.

## The benchmark

Status: **needed**.

A converged CPU determinant QMC result on the same lattice and parameters is the reference, and it is run with a longer sampling time. The held-out parameter sets are chosen by the benchmark keepers after the port is frozen, and each is run on both codes with the same random seeds where possible. Reference hardware is one 32-core CPU node and one H100 GPU. The harness reports the observable errors, the statistical error and the speed-up.

## What exists today

Determinant QMC is implemented in several open CPU codes, and it is the standard method for sign-free Hubbard models. GPU ports exist for some lattices, but they are not standard. The sampling needs careful numerical stability, which is the main reason ports are slow to build.

## Where to start

Port the matrix update step to the GPU and check that a short run reproduces the CPU sampling chain for a fixed seed. Batch independent walkers so the device stays busy. Measure the energy on a 4×4×2 lattice against the reference, and then scale to 8×8×2. Add the stabilisation step that keeps long runs accurate, and time the full job.

## What counts

Meets the target if the observable, time and speed-up lines hold on held-out parameter sets. Partial credit goes to a GPU run that matches the CPU chain for a fixed seed and to a 4×4×2 lattice result within the observable target.
