---
id: one-dimensional-long-range-mps-solver
title: An MPS solver for one-dimensional electrons with long-range hopping
short: A matrix product state code for one-dimensional electrons with long-range interactions, where standard codes lose accuracy.
field: quantum-matter
tags:
- matrix-product-state
- long-range-interactions
- one-dimensional
- electrons
- dmrg
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Quantum simulators with long-range couplings could be checked against a trusted classical solver for chains with many sites.
target:
- metric: Ground-state energy of a 1D chain with power-law interactions, 64 sites, against an exact or reference result, relative error
  goal: ≤ 10⁻⁴
- metric: Entanglement entropy at the half chain, against a converged reference at higher bond dimension, absolute error
  goal: ≤ 10⁻³
- metric: Wall time for one ground-state search on a 128-site chain at bond dimension 500, one 16-core CPU node
  goal: ≤ 3 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: A few CPU-hours for each chain on a single node.
starting_points:
- name: TeNPy
  url: https://github.com/tenpy/tenpy
  note: An open Python library for matrix product state and DMRG calculations in one dimension.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A matrix product state is the one-dimensional form of a tensor network, and it is the workhorse for chains of electrons and spins. Long-range interactions break the nearest-neighbour structure that makes the method cheap. Each extra range adds bond dimension, so accuracy drops when the couplings reach far.

Some approaches for long-range couplings use a sum of short-range terms. This keeps the cost low but can be inaccurate for the slow power-law decay seen in many devices and materials. Results also depend on how the sum is cut off.

The task is to build an MPS solver for electrons with power-law hopping and interactions. It should handle chains of up to 128 sites and give the ground state and entanglement with stated accuracy.

## Why it matters

Researchers comparing trapped-ion or Rydberg-type quantum simulators with a classical reference would use it on day one to check the simulator's ground state on chains too large for exact diagonalization.

## The benchmark

Status: **needed**.

Exact diagonalization on short chains of up to about 20 sites gives exact energies. Longer chains are compared with a converged reference from the same method at higher bond dimension, and with an independent code on held-out couplings chosen by the benchmark keepers after the solver is frozen. Reference hardware is one 16-core CPU node. The harness reports the energy error, the entanglement error and the run time.

## What exists today

One-dimensional DMRG and MPS codes are mature, and open libraries handle nearest-neighbour models well. Long-range models are supported through sum-of-exponential or direct approaches, which work at moderate range. Accuracy for slow power-law decay over many sites is less well documented.

## Where to start

Set up a 20-site chain with power-law hopping and check the energy against exact diagonalization. Add the long-range terms as a matrix product operator, and test the cutoff in the power-law expansion. Scale up to 64 and 128 sites, and track the entanglement against bond dimension. Compare with the independent code on the held-out couplings.

## What counts

Meets the target if the energy, entanglement and time lines hold on held-out couplings. Partial credit goes to exact agreement on a 20-site chain and to a 64-site result converged within the energy target.
