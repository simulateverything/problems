---
id: nambu-superconducting-dmft-solver
title: A superconducting impurity solver for DMFT
short: An impurity solver that treats s-wave pairing inside DMFT, so that a correlated superconductor can be studied with the same loop.
field: quantum-matter
tags:
- superconductivity
- dmft
- nambu
- impurity-solver
- pairing
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could test whether strong correlation changes the pairing strength in a metal, instead of assuming a fixed pairing picture.
target:
- metric: Superconducting gap at the same parameters, against an exact-diagonalization reference on an 8-site cluster, relative error
  goal: ≤ 10%
- metric: Transition temperature for a held-out attractive Hubbard model, against a trusted quantum Monte Carlo result, relative error
  goal: ≤ 15%
- metric: Wall time for one self-consistent superconducting DMFT loop, one 32-core CPU node
  goal: ≤ 48 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: A few CPU-days per parameter point on one node. Temperature scans multiply the cost.
starting_points:
- name: TRIQS
  url: https://github.com/TRIQS/triqs
  note: Open many-body toolkit with DMFT loops where a Nambu-basis solver could be added.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Superconductivity happens when electrons pair up and move without resistance. Standard DMFT is built for normal metals and cannot describe pairing directly. Extending it means adding anomalous terms to the impurity problem, so that pairs of electrons can form on the atom and in the bath.

The impurity solver has to keep these terms, and each approximation can shift the pairing strength. Without care, the calculated transition temperature depends on the choice of bath and cutoff. The problem gets worse when the pairing is weak.

The task is to build an impurity solver with pairing, in a Nambu basis, that plugs into a DMFT loop. It should give the gap and the transition temperature for attractive and repulsive models, checked against trusted results.

## Why it matters

Theorists studying superconductivity in correlated metals would use it on day one to check whether local correlation changes the pairing strength, rather than relying on a mean-field pairing guess.

## The benchmark

Status: **needed**.

The 8-site exact-diagonalization gap is the reference for the gap test. The transition temperature reference is a trusted quantum Monte Carlo result for a held-out attractive Hubbard model with parameters chosen by the benchmark keepers after the code is frozen. Reference hardware is one 32-core CPU node. The harness reports the gap error, the transition temperature error and the run time.

## What exists today

Superconducting DMFT has been done in several research codes, usually for specific models. The solvers are less tested than normal-state solvers, and results depend on the bath and cutoff used. Open tools that work across models with a documented accuracy are rare.

## Where to start

Start with a single-orbital attractive Hubbard model and reproduce the 8-site exact gap. Add the Nambu basis to the bath and check that the normal state is unchanged when the pairing is switched off. Then scan temperature to find the transition, and compare it with the quantum Monte Carlo result on the held-out model.

## What counts

Meets the target if the gap, transition temperature and time lines hold on held-out models. Partial credit goes to a solver that reproduces the normal state and the exact gap, and to one that gives a transition temperature within 30% of the reference.
