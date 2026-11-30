---
id: su2-symmetric-tensor-network-library
title: A spin-rotation-symmetric tensor network library
short: A library that keeps spin rotation symmetry built into its tensor network calculations, so that spin systems run faster and with fewer errors.
field: quantum-matter
tags:
- tensor-network
- dmrg
- symmetry
- spin-systems
- library
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could run spin-chain and ladder studies with symmetry-built codes, instead of writing and checking their own sector bookkeeping each time.
target:
- metric: Ground-state energy of a 4×4 spin-1/2 Heisenberg cluster, against exact diagonalization, relative error
  goal: ≤ 10⁻⁸
- metric: Wall time for a 12×12 spin-1/2 Heisenberg ground state at bond dimension 1000, one H100 GPU
  goal: ≤ 2 h
- metric: Deviation of the total spin S² of the converged 12×12 ground state from its exact value, double precision
  goal: ≤ 10⁻⁸
- metric: Licence
  goal: OSI-approved, builds from source
compute: A laptop for development. The 12×12 benchmark needs one GPU for a few hours.
starting_points:
- name: ITensor
  url: https://itensor.org
  note: An open tensor network library with a mature DMRG implementation to compare against.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A tensor network stores the quantum state of many spins as a chain or grid of small arrays. Real spin models conserve total spin, and that symmetry can be built into the arrays. Doing so shrinks the work and removes a whole class of numerical noise, so the state stays exactly on the right spin sector.

Many codes handle symmetry only for particle number, or handle spin by checking after the fact. That wastes compute, and small leaks in the spin can grow during a long calculation. Writing symmetry-aware code by hand is slow and easy to get wrong.

The task is to build a library that treats spin rotation symmetry natively in the tensors. It should give exact spin quantum numbers and run the benchmark cases on a GPU within the time limit.

## Why it matters

Condensed-matter groups studying spin chains and ladders would use it on day one to get the ground state in the right spin sector without writing their own symmetry bookkeeping.

## The benchmark

Status: **needed**.

A 4×4 Heisenberg cluster is solved by exact diagonalization, which is exact up to numerical precision. The 12×12 case is compared against an independent tensor network code run at the same bond dimension, on lattices and couplings chosen by the benchmark keepers after the library is frozen. Reference hardware is one H100 GPU. The harness reports the energy error, the spin error and the run time.

## What exists today

Open tensor network libraries such as ITensor support symmetry-conserving DMRG and are widely used. Symmetry handling is available but has to be set up for each model. Benchmarks for two-dimensional spin systems at large bond dimension are costly, and results from different codes are rarely compared on the same settings.

## Where to start

Write the spin-1/2 tensor with SU(2) Clebsch-Gordan coefficients and check the 4×4 cluster against exact diagonalization. Add the symmetry blocks and confirm the total spin stays exact through a sweep. Move the largest contractions to the GPU. Then run the 12×12 case at increasing bond dimension and compare with the reference code.

## What counts

Meets the target if the energy, time and spin lines hold on the held-out lattices. Partial credit goes to exact agreement on the 4×4 cluster and to a one-dimensional SU(2)-symmetric DMRG that keeps the spin exact.
