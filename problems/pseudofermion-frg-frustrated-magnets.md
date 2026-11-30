---
id: pseudofermion-frg-frustrated-magnets
title: A pseudofermion functional renormalization group code for frustrated magnets
short: A field-theory-style numerical code for quantum spin models with frustration, which treats the spins through auxiliary fermions and flows to low energies.
field: quantum-matter
tags:
- functional-renormalization-group
- pseudofermion
- frustrated-magnets
- spin-liquid
- field-theory
difficulty: 80
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could study spin models in the two-dimensional thermodynamic limit with a method that does not depend on cluster size.
target:
- metric: Ground-state energy per site of the triangular Heisenberg model, against a converged reference, relative error
  goal: ≤ 2%
- metric: Position of the ordering transition in a held-out J2/J1 model on the square lattice, against a converged reference, absolute error
  goal: ≤ 0.03
- metric: Wall time for one flow to low energy on a 2D lattice model, one 32-core CPU node
  goal: ≤ 24 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: A few CPU-days per parameter point on one node. The vertex truncation sets the cost.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Functional renormalization group is a method that follows how interactions change as the energy scale is lowered. For frustrated spin models, the spins are first written in terms of auxiliary fermions, the pseudofermions. The flow then runs from high to low energy, and the approximations are controlled by how many interaction vertices are kept.

Truncations of the vertex and the choice of the starting point affect the answer. The method can miss small energy scales, and its results for the phase boundaries are not always checked against trusted calculations.

The task is to write a pseudofermion functional renormalization group code for spin models on two-dimensional lattices. It must control the truncation, give the ground-state energy and an ordering transition on held-out models, and report the convergence with truncation.

## Why it matters

Theorists studying frustrated magnets in two dimensions would use it on day one to get infinite-lattice energies and transition points for models that finite clusters cannot resolve.

## The benchmark

Status: **needed**.

A converged reference energy for the triangular Heisenberg model comes from a published high-accuracy calculation and an independent method. The held-out square-lattice J2/J1 transition is compared with a converged quantum Monte Carlo or series reference, on couplings chosen by the benchmark keepers after the code is frozen. Reference hardware is one 32-core CPU node. The harness reports the energy error, the transition error and the run time.

## What exists today

Pseudofermion functional renormalization group has been applied to several frustrated spin models in the literature, with good results for some energies. Results depend on the vertex truncation, and the approach is less established than exact or Monte Carlo methods. Open codes with documented truncation convergence are limited.

## Where to start

Implement the flow for a single-site model, and check that it reproduces a known exact limit. Add the pseudofermion vertices on a small lattice and compare the energy with exact diagonalization. Raise the truncation order and track the convergence. Then compute the triangular energy and the square-lattice transition on the held-out couplings.

## What counts

Meets the target if the energy, transition and time lines hold on held-out models. Partial credit goes to a flow that reproduces the exact single-site limit and to a triangular energy within 5% at the highest truncation tried.
