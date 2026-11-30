---
id: fermionic-peps-library-two-dimensions
title: A fermionic PEPS library for two-dimensional electrons
short: A tensor network library that keeps the sign rules of fermions exact in two dimensions, so that electron states are not distorted by the method.
field: quantum-matter
tags:
- fermionic-peps
- tensor-network
- fermions
- two-dimensional
- electrons
difficulty: 88
benchmark: needed
status: open
reviewed: false
unlocks: Two-dimensional electron models could be solved variationally at finite doping, a regime where spin-only tensor networks do not apply.
target:
- metric: Ground-state energy of a 4×4 spinful Hubbard cluster, against exact diagonalization, relative error
  goal: ≤ 10⁻³
- metric: Fermion sign and particle-number expectation values on a 6×6 lattice, against a trusted quantum Monte Carlo result, absolute error
  goal: ≤ 0.01
- metric: Wall time for one ground-state optimisation on a 10×10 lattice at bond dimension 6, one H100 GPU
  goal: ≤ 24 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: One GPU for days per parameter point. Fermionic contractions add a large overhead over spin-only versions.
starting_points:
- name: ITensor
  url: https://itensor.org
  note: An open tensor network library with tools for fermionic and symmetry-aware tensors.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Electrons are fermions, and their wavefunction changes sign when two of them swap places. Tensor networks built for spins do not respect this rule by default. Fermionic tensor networks encode the sign rule in the tensors, so that the state has the right statistics. This is needed for any two-dimensional model with mobile electrons.

The sign rule makes the contraction of two-dimensional networks much harder, and approximate contraction can add errors that are hard to see. Few codes manage both the fermion signs and the two-dimensional contraction at useful bond dimensions.

The task is to build a fermionic PEPS library that handles spinful electrons on a lattice, keeps the sign rule exact, and reaches the energy and particle-number targets on held-out models.

## Why it matters

Theorists studying doped two-dimensional electron models would use it on day one to get variational states for mobile electrons, a regime that spin-only tensor networks cannot describe.

## The benchmark

Status: **needed**.

Exact diagonalization on a 4×4 spinful Hubbard cluster gives an exact energy. The 6×6 particle-number and sign checks use a trusted quantum Monte Carlo result on the same parameters, and held-out models are chosen by the benchmark keepers after the library is frozen. Reference hardware is one H100 GPU. The harness reports the energy error, expectation values and time.

## What exists today

Fermionic PEPS methods have been developed in research groups and applied to small Hubbard-type clusters. Their contraction is costly, and bond dimensions are limited. Open libraries that handle fermionic tensors on two-dimensional lattices at useful sizes are not standard.

## Where to start

Build a fermionic tensor for a single site with spin, and check that the sign rule holds under swaps. Assemble a 2×2 network and compare the energy with exact diagonalization. Extend to 4×4, and add an approximate contraction whose accuracy you can control. Then compare the particle-number expectation values with the quantum Monte Carlo reference on the held-out parameters.

## What counts

Meets the target if the energy, expectation value and time lines hold on held-out models. Partial credit goes to exact sign-rule checks and an energy match on a 4×4 cluster, and to a 6×6 run that matches particle number within 0.05.
