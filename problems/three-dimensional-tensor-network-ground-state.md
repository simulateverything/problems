---
id: three-dimensional-tensor-network-ground-state
title: A three-dimensional tensor network ground-state solver
short: A tensor network solver for quantum spins on a cubic lattice, extending the method beyond the chain and plane to three dimensions.
field: quantum-matter
tags:
- three-dimensional
- tensor-network
- peps
- cubic-lattice
- spin-models
difficulty: 80
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could study three-dimensional magnets and lattice models with a variational method, where quantum Monte Carlo is limited by the sign problem.
target:
- metric: Ground-state energy per site of the cubic-lattice spin-1/2 Heisenberg model, against a converged quantum Monte Carlo reference, relative error
  goal: ≤ 0.5%
- metric: Ground-state energy per site of a 4×4×4 cluster, against exact diagonalization, relative error
  goal: ≤ 10⁻³
- metric: Wall time to converge one cubic-lattice ground state at bond dimension 4, one H100 GPU
  goal: ≤ 48 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: One GPU for days per model point. Contraction of the three-dimensional network is the main cost.
starting_points:
- name: ITensor
  url: https://itensor.org
  note: An open tensor network library with building blocks that a three-dimensional code can reuse.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Tensor networks work well for chains and for two-dimensional grids. Three-dimensional lattices are harder, because the network has more bonds per tensor and the contraction grows much faster. Many three-dimensional magnets and lattice models are not solved by any tensor network method yet.

Quantum Monte Carlo is the usual tool for three-dimensional spin models, and it works well for the Heisenberg case. It fails for frustrated or fermionic models because of the sign problem. A variational three-dimensional method would give a second route to those cases, but it has to be cheap enough to run.

The task is to build a three-dimensional tensor network solver for spin-1/2 models on a cubic lattice. It must match a converged Monte Carlo energy for the Heisenberg case and reach the cluster accuracy on small lattices.

## Why it matters

Condensed-matter theorists studying three-dimensional magnets would use it on day one to get a ground state for models that Monte Carlo cannot treat, and to check the sign-free cases against Monte Carlo.

## The benchmark

Status: **needed**.

Exact diagonalization on a 4×4×4 cluster gives an exact energy. The infinite-lattice Heisenberg energy is compared with a converged quantum Monte Carlo reference. The benchmark keepers choose held-out couplings and a frustration parameter after the solver is frozen, and compare those against an independent Monte Carlo code. Reference hardware is one H100 GPU. The harness reports the energy errors and run time.

## What exists today

Three-dimensional tensor network methods exist in research codes for small cells and simple models. Their contraction is costly, and bond dimensions reached are modest. Open solvers that a new user can run on standard lattices with a documented benchmark are not widely available.

## Where to start

Write the three-dimensional tensor for a single cell and check a 2×2×2 cluster against exact diagonalization. Add the contraction scheme for a 4×4×4 cluster and track the energy against bond dimension. Move to the infinite-lattice setting with a small unit cell, and compare the Heisenberg energy with the quantum Monte Carlo reference. Then run the held-out couplings.

## What counts

Meets the target if the energy and time lines hold on held-out models. Partial credit goes to exact agreement on a 4×4×4 cluster and to an infinite-lattice Heisenberg energy within 2%.
