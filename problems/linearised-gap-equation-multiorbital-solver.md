---
id: linearised-gap-equation-multiorbital-solver
title: A linearised gap equation solver for multi-orbital pairing
short: A solver that finds which pairing symmetry is favoured by a multi-orbital model of electrons, for comparison with measured gap patterns.
field: quantum-matter
tags:
- pairing-symmetry
- gap-equation
- multi-orbital
- superconductivity
- eigenvalue-solver
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Theorists could state which pairing pattern a multi-orbital model predicts, and compare it directly with phase-sensitive or gap-mapping experiments.
target:
- metric: Leading pairing eigenvalue for a 2-orbital test model, against a converged reference calculation, relative error
  goal: ≤ 1%
- metric: Predicted pairing symmetry for 15 held-out multi-orbital models, fraction matching the reference calculation
  goal: ≥ 90%
- metric: Wall time for one eigenvalue scan over 200 interaction points on a 128×128 momentum grid, one 32-core CPU node
  goal: ≤ 2 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: Minutes to hours per model on one CPU node. The momentum grid sets the cost.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In many superconductors, the pairing pattern in momentum space, called the gap symmetry, is set by the interactions between electrons in different orbitals. A common approach is to solve the linearised gap equation: find the interaction pattern that gives the largest pairing eigenvalue. The eigenvector then gives the favoured pairing symmetry.

The answer depends on the model, the momentum grid and the number of orbitals, and small changes can switch the favoured symmetry. Many papers report the symmetry without checking how stable it is.

The task is to write a solver for the linearised gap equation for multi-orbital models. It should return the leading eigenvalue and symmetry, check their stability on the grid, and match a converged reference on held-out models.

## Why it matters

Theorists modelling multi-orbital superconductors would use it on day one to see which gap pattern a model favours, and whether that matches the gap structure that experiments measure.

## The benchmark

Status: **needed**.

A converged reference calculation on the same 2-orbital test model gives the leading eigenvalue. The 15 held-out multi-orbital models are chosen by the benchmark keepers after the solver is frozen, and the reference pairing symmetries come from an independent calculation on a finer grid. Reference hardware is one 32-core CPU node. The harness reports the eigenvalue error, the symmetry agreement and the run time.

## What exists today

Linearised gap equation solvers are standard in the study of multi-orbital and spin-fluctuation pairing, and many research codes implement them. Grid convergence and the choice of symmetry basis are often not documented. Shared benchmarks for held-out multi-orbital models are not common.

## Where to start

Set up the gap equation for a single-orbital model and check the leading eigenvalue against a known result. Extend to two orbitals and compare with the converged reference. Add the momentum-grid convergence check, and find the grid at which the symmetry label stops changing. Then run the held-out models and compare with the independent calculation.

## What counts

Meets the target if the eigenvalue, symmetry and time lines hold on the held-out models. Partial credit goes to a correct eigenvalue for a 2-orbital test model and to a stable symmetry label across three grid sizes on one held-out model.
