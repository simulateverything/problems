---
id: neural-holstein-ground-state
title: A neural wavefunction for electrons coupled to lattice vibrations
short: A neural network that represents the ground state of electrons coupled to lattice vibrations, accurate enough to trust in the strong-coupling regime.
field: quantum-matter
tags:
- neural quantum states
- holstein model
- electron-phonon
- variational monte carlo
- lattice
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Theorists could study how strong electron-phonon coupling changes a metal's ground state, on lattices too big for exact methods.
target:
- metric: Ground-state energy vs exact diagonalization on a 12-site Holstein chain, relative error across coupling values
  goal: ≤ 0.5 %
- metric: Ground-state energy vs a converged DMRG reference on a 32-site chain, relative error at three couplings
  goal: ≤ 1 %
- metric: Wall time to converge one coupling point on a 32-site chain, one H100 GPU
  goal: ≤ 4 h
compute: Variational optimisation of a network with thousands to millions of parameters, using sampled configurations of electrons and phonons. A GPU is needed for the larger systems.
starting_points:
- name: NetKet
  url: https://www.netket.org
  note: Open JAX library for neural quantum states and variational Monte Carlo, a good base for this work.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In many materials, electrons interact with the vibrations of the crystal lattice. In the Holstein model, a simple version of this, each electron is coupled to a vibrating site. When the coupling is strong, the electrons and the lattice distortions become tied together, and simple pictures fail.

Exact diagonalization handles only small systems. Tensor networks work well in one dimension, but are weaker for the two-dimensional case. Neural quantum states can represent the ground state for larger lattices, but the phonons add a second kind of degree of freedom that the network must handle, and its accuracy is harder to check.

The task is a neural wavefunction for the Holstein model that gives ground-state energies and correlations, checked against exact and converged reference results. It must show that its accuracy holds at strong coupling, where the simple checks are weakest.

## Why it matters

Researchers who study how lattice vibrations affect superconductivity and charge order use these ground states to test theories. A reliable neural method lets them reach lattice sizes where the strong-coupling behaviour is visible.

## The benchmark

Status: **needed**.

Reference data come from exact diagonalization of a 12-site Holstein chain, and from a converged DMRG run on a 32-site chain. The benchmark uses couplings and phonon frequencies fixed after the code is frozen, plus a second set of couplings held back for the final check. The harness reports the energy error against exact and converged references, and the wall time for one coupling point on one reference GPU.

## What exists today

Neural quantum states have been applied to several electron and spin models, and to some lattice models with phonons. Exact methods are limited to small systems, and DMRG is accurate in one dimension but costly for wider systems. Accuracy of neural states at strong electron-phonon coupling is less tested than at weak coupling.

## Where to start

- Reproduce the exact energy of a 6-site Holstein chain with a simple network.
- Add phonon degrees of freedom with a suitable encoding, and check against exact results at weak coupling.
- Increase the coupling, and track the error against exact diagonalization.
- Scale to 32 sites and compare with the converged DMRG reference.

## What counts

Meeting the energy targets at strong coupling on the held-out couplings earns full credit. A network that matches exact energies at weak and moderate coupling earns partial credit.
