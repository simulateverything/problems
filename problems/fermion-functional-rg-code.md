---
id: fermion-functional-rg-code
title: An open functional renormalization group code for lattice fermions
short: An open code that follows how interactions between lattice electrons change from high to low energy, to locate instabilities.
field: quantum-matter
tags:
- functional renormalization group
- lattice fermions
- instabilities
- renormalization
- many-body
difficulty: 65
benchmark: needed
status: open
reviewed: false
unlocks: Groups could map the competing instabilities of a lattice model in one run, instead of building a new flow equation each time.
target:
- metric: Critical scale and leading instability vs exact diagonalization on a 16-site cluster of a 1D Hubbard chain, relative error
  goal: ≤ 10 %
- metric: Leading instability on a 2D lattice vs a converged reference, same model and parameters, agreement
  goal: Same instability in at least 90 % of parameter points
- metric: Wall time for a parameter sweep of 50 points, one 64-core CPU node
  goal: ≤ 4 h
compute: Integration of coupled flow equations for many vertex functions over a momentum grid. A CPU node is enough for sweeps.
starting_points:
- name: TRIQS
  url: https://triqs.github.io/
  note: Open many-body toolkit with tools for lattice Green's functions that an fRG code can use.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The functional renormalization group follows how the interactions between electrons change as the energy scale is lowered. Along the way, the couplings can grow, and the growth points to an instability, such as a magnet, a charge pattern or a superconductor. The method is a way to see which instability a lattice model prefers.

In practice, the flow equations are large and must be truncated, and the truncation can change the answer. Codes differ in what they keep, and comparing them is hard.

The task is an open code that sets up the flow for a lattice fermion model, integrates it, and reports the leading instability and its scale. It should be checked against exact results on small clusters, and against a converged reference on larger lattices.

## Why it matters

Theorists who map the phase diagram of lattice electron models use the leading instability to choose which phases to study further. An open code gives a common starting point, so that results can be compared across groups.

## The benchmark

Status: **needed**.

Reference data come from exact diagonalization of a 16-site one-dimensional Hubbard chain, and from a converged reference method on a 2D lattice. The benchmark uses model parameters fixed after the code is frozen, and a second set of parameters held back for the final check. The harness reports the critical scale error on the cluster, the agreement of leading instabilities on the lattice, and the sweep time on one reference node.

## What exists today

Functional renormalization group codes are used in several groups, mostly built in-house. Their truncations differ, and the sign of a weak instability can depend on the truncation. Public, tested codes for lattice fermions are scarce.

## Where to start

- Reproduce the flow of a one-dimensional Hubbard chain at weak coupling, and compare with the exact cluster scale.
- Extend to a two-dimensional lattice, and test the leading instability at a few parameters.
- Add a systematic check of the truncation, and report how the answer changes.
- Run the sweep and compare with the converged reference.

## What counts

Meeting the cluster and lattice agreement targets on held-out parameters earns full credit. A code that gets the one-dimensional cluster right with a stated truncation earns partial credit.
