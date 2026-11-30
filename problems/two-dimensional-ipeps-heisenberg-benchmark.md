---
id: two-dimensional-ipeps-heisenberg-benchmark
title: An iPEPS code benchmarked on the square-lattice Heisenberg model
short: An infinite projected entangled pair state code for two-dimensional spin and electron lattices, validated on the best-known benchmark model.
field: quantum-matter
tags:
- ipeps
- peps
- square-lattice
- heisenberg-model
- variational
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could study two-dimensional lattice models in the thermodynamic limit, with a variational method that can be checked against trusted benchmarks.
target:
- metric: Ground-state energy per site of the square-lattice spin-1/2 Heisenberg model, against a converged quantum Monte Carlo reference, relative error
  goal: ≤ 10⁻³
- metric: Staggered magnetisation, against a converged quantum Monte Carlo reference, relative error
  goal: ≤ 1%
- metric: Wall time to converge the ground state at bond dimension 6, one H100 GPU
  goal: ≤ 4 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: One GPU for a few hours per model point. Higher bond dimension scales steeply.
starting_points:
- name: ITensor
  url: https://itensor.org
  note: An open tensor network library whose tensor tools can support a PEPS code.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

An infinite projected entangled pair state, or iPEPS, is a tensor network for two-dimensional lattices in the infinite-size limit. It is built from a single tensor repeated across the plane, and it is optimised to lower the energy of a chosen model. It gives a direct route to two-dimensional physics that chains cannot reach.

The contraction of the two-dimensional network is approximate, and the accuracy depends on how that contraction is handled. Results can look converged while still missing the right answer, so benchmarks on well-known models are essential.

The task is to build an iPEPS code that reaches a trusted ground-state energy and magnetisation for the square-lattice Heisenberg model, using a fixed contraction scheme and a documented convergence procedure.

## Why it matters

Theorists studying two-dimensional magnets and lattice electrons would use it on day one to get infinite-lattice ground states for new models, where finite clusters are too small to answer the question.

## The benchmark

Status: **needed**.

The reference values come from converged quantum Monte Carlo results for the square-lattice Heisenberg model, which is sign-free and has been studied in detail. The benchmark keepers choose held-out couplings and a further frustration parameter after the code is frozen, and use an independent Monte Carlo code for those. Reference hardware is one H100 GPU. The harness reports the energy error, magnetisation error and time.

## What exists today

iPEPS codes exist in several research groups and are used for the square-lattice Heisenberg model with good accuracy at moderate bond dimension. Their contraction schemes differ, and results at high bond dimension are costly. Open codes that a new user can run with a documented benchmark are less common.

## Where to start

Reproduce the energy of the square-lattice Heisenberg model at low bond dimension, and compare with the quantum Monte Carlo reference. Choose a contraction scheme and test its cut-off. Increase the bond dimension and track convergence in the energy and magnetisation. Then run the held-out frustrated cases.

## What counts

Meets the target if the energy, magnetisation and time lines hold on held-out models. Partial credit goes to a code that reproduces the Heisenberg energy within 1% and to one that reaches the magnetisation target at bond dimension 4.
