---
id: kondo-lattice-tensor-network-solver
title: A tensor network solver for the Kondo lattice model
short: A solver for a lattice where local magnetic moments interact with mobile electrons, which sets the stage for heavy-fermion behaviour.
field: quantum-matter
tags:
- kondo-lattice
- tensor-network
- heavy-fermions
- dmrg
- magnetic-moments
difficulty: 75
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could check the phase diagram of heavy-fermion models on lattices, where mean-field theories give different answers.
target:
- metric: Ground-state energy of a 1D Kondo lattice with 24 sites, against exact diagonalization, relative error
  goal: ≤ 10⁻⁴
- metric: Spin-spin correlation between local moments at distance 4, against a converged reference at higher bond dimension, absolute error
  goal: ≤ 0.005
- metric: Wall time for one ground-state search on a 2-leg ladder with 24 rungs, one 32-core CPU node
  goal: ≤ 72 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: A few CPU-days per parameter point on one node for the ladder. The one-dimensional checks are minutes.
starting_points:
- name: TeNPy
  url: https://github.com/tenpy/tenpy
  note: An open library for one-dimensional tensor network calculations with tools for mixed spin and fermion sites.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The Kondo lattice has two kinds of particle on each site: local magnetic moments and mobile electrons. Their interaction can make the moments disappear into a heavy electron liquid, or leave them ordered. This competition is the basis for many heavy-fermion materials, and it is still not fully understood.

Mean-field theories give different answers for the phase boundaries, and the sign problem blocks many quantum Monte Carlo approaches. Tensor networks can handle the one-dimensional case well, but a ladder with two legs is much harder to get right.

The task is to build a solver for the Kondo lattice that handles mixed sites with a moment and a mobile electron. It should compute the ground state on one-dimensional chains and two-leg ladders, and report the spin correlations within the accuracy targets.

## Why it matters

Theorists modelling heavy-fermion metals would use it on day one to test whether a mean-field phase picture holds on a lattice where the physics can be checked accurately.

## The benchmark

Status: **needed**.

Exact diagonalization on 24-site one-dimensional chains gives exact energies for the chain test. Ladder cases are compared with a converged reference from the same code at higher bond dimension and with an independent code, on held-out couplings chosen by the benchmark keepers after the solver is frozen. Reference hardware is one 32-core CPU node. The harness reports energy errors, correlation errors and time.

## What exists today

Tensor network studies of the one-dimensional Kondo lattice are published and reproducible in research codes. Two-leg ladders are harder, and results depend on the bond dimension and the cut-off. Open solvers with documented accuracy for the ladder are rare.

## Where to start

Set up the one-dimensional Kondo chain with mixed sites and check the energy against exact diagonalization on 24 sites. Add a second leg and a rung coupling, and track the spin correlations as bond dimension grows. Compare with the independent code on the held-out couplings. Report the ladder cases that do not converge.

## What counts

Meets the target if the energy, correlation and time lines hold on held-out couplings. Partial credit goes to exact agreement on the 24-site chain and to a converged two-leg ladder result within the correlation target.
