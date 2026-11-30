---
id: gpu-lanczos-impurity-solver
title: A GPU exact-diagonalization impurity solver
short: An exact-diagonalization solver for the DMFT impurity problem that runs on one GPU and handles larger bath sizes than CPU codes.
field: quantum-matter
tags:
- exact-diagonalization
- gpu
- impurity-solver
- lanczos
- dmft
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Users could solve DMFT impurity problems with more bath sites, which reduces the error from truncating the bath.
target:
- metric: Local Green's function on Matsubara frequencies, against a CPU exact-diagonalization reference, 10-site bath, maximum error
  goal: ≤ 10⁻⁴
- metric: Wall time for one impurity solve with 14 bath sites in a single orbital, one H100 GPU
  goal: ≤ 60 s
- metric: Largest bath size solved within 24 GB of GPU memory, single orbital
  goal: ≥ 14 sites
- metric: Licence
  goal: OSI-approved, builds from source
compute: One GPU for a few hours of testing. Each full impurity solve takes about a minute at the target size.
starting_points:
- name: TRIQS
  url: https://github.com/TRIQS/triqs
  note: Open many-body toolkit with DMFT loops that can call a new impurity solver.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Exact diagonalization is one of the oldest ways to solve an impurity problem. The impurity is coupled to a small set of bath sites, and the many-body state is built and diagonalised directly. The answer is exact for the chosen bath, but the number of states grows exponentially with the number of sites, so the bath must stay small.

Small baths can give a bath error that is hard to control. Larger baths are more accurate, but CPU memory and time limit how far a solver can go. Graphics processors can do the heavy linear algebra much faster, but the Lanczos steps that dominate the work have an awkward memory pattern.

The task is to write an exact-diagonalization impurity solver that runs on one GPU, uses Lanczos methods, and reaches at least 14 bath sites for a single orbital while staying accurate.

## Why it matters

DMFT users who need accurate impurity solutions for a single correlated orbital would use it on day one to reduce the error from a small bath without moving to a costlier cluster of machines.

## The benchmark

Status: **needed**.

The reference is a CPU exact-diagonalization code run on the same impurity models with bath sizes up to 10 sites, which is exact for those sizes. Held-out models with 12 to 14 bath sites are chosen by the benchmark keepers after the code is frozen, and their reference values come from a second, independent CPU code. The reference hardware is one H100 GPU for speed. The harness reports errors, timings and the largest bath size solved.

## What exists today

Exact-diagonalization impurity solvers run on CPUs in many research codes, and some use GPU linear algebra for parts of the work. Bath sizes of around 10 are common. Going beyond that on a single GPU takes careful memory handling, and few open codes do it.

## Where to start

Write the Hamiltonian in a symmetry-reduced basis, such as fixed spin and charge sectors, and test the Lanczos code on the 10-site reference. Move the matrix-vector product to the GPU and keep the vectors resident. Then add the 12 and 14-site cases and check that the memory fits. Compare the Green's function with the CPU result at each step.

## What counts

Meets the target if the error, time and bath-size lines hold on held-out models. Partial credit goes to a GPU solver that matches the 10-site reference and to one that reaches 12 bath sites within the memory limit.
