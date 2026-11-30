---
id: open-neural-chain-wavefunction-code
title: An open neural wavefunction code for one-dimensional electron chains
short: An open, tested code that builds neural wavefunctions for chains of interacting electrons, so that the method can be reused and checked by others.
field: quantum-matter
tags:
- neural quantum states
- open source
- one dimension
- hubbard chain
- reproducibility
difficulty: 15
benchmark: needed
status: open
reviewed: false
unlocks: Students and method developers could start from a tested neural wavefunction for chains, instead of building one from scratch for each study.
target:
- metric: Ground-state energy vs exact diagonalization on a 12-site Hubbard chain, relative error
  goal: ≤ 0.1 %
- metric: Ground-state energy vs a converged DMRG reference on a 40-site chain, relative error
  goal: ≤ 0.5 %
- metric: Wall time for one ground state on a 40-site chain, one H100 GPU
  goal: ≤ 1 h
compute: Variational optimisation on a chain of a few dozen sites, with a modest number of parameters. A single GPU is enough.
starting_points:
- name: NetKet
  url: https://www.netket.org
  note: Open library for neural quantum states and variational Monte Carlo, a good base for a chain code.
- name: ITensor
  url: https://itensor.org
  note: Tensor network and DMRG tools, a source of the converged reference for chains.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Neural quantum states are now a common tool for lattice electrons, but many published codes are hard to install, tied to one study, or lack the checks that would let others trust them. For chains of electrons, reliable references exist, so a good code can be tested in detail.

The task is an open code that builds and optimises a neural wavefunction for a one-dimensional Hubbard chain, with the symmetries of the model built in. It should come with tests against exact diagonalization on small chains and against a converged reference on longer ones, and it should be easy for others to run.

The code is a careful engineering task. Its value is in being correct, documented and checked, so that later work on larger lattices starts from a trusted base.

## Why it matters

Students and researchers building neural methods for lattice electrons need a trusted starting point. A tested open code saves them from repeating basic checks, and makes results easier to compare.

## The benchmark

Status: **needed**.

Reference data come from exact diagonalization of a 12-site Hubbard chain, and from a converged DMRG reference on a 40-site chain. The benchmark uses parameter values fixed after the code is frozen, and a second set of chain lengths held back for the final check. The harness reports the energy error on both references, the test coverage, and the wall time for one ground state on one reference GPU.

## What exists today

Several open neural quantum state libraries exist and are maintained, and they include one-dimensional examples. Tests against exact diagonalization are common in tutorials. A chain code with a full set of converged checks and a documented benchmark protocol is less common.

## Where to start

- Build the wavefunction for a 6-site chain, and check the energy against exact diagonalization.
- Add the symmetries of the model, and check that the energy does not change.
- Scale to 12 sites, and add the checks as automated tests.
- Extend to 40 sites and compare with the DMRG reference.

## What counts

Meeting the energy targets on both references, with a documented and tested code, earns full credit. A code that passes the exact diagonalization checks on short chains earns partial credit.
