---
id: fixed-node-qmc-automatic-nodal-surfaces
title: Quantum Monte Carlo with automatic nodal surfaces
short: A random-sampling method for electron energies whose main error is set by a surface that the method currently needs a person to choose, and a way to choose it automatically.
field: chemistry
tags:
- quantum monte carlo
- fixed node
- nodal surface
- electronic structure
- stochastic
difficulty: 85
benchmark: needed
status: open
reviewed: false
unlocks: Quantum Monte Carlo could give near-exact energies for molecules with many electrons, without a researcher designing the nodal surface for each system.
target:
- metric: Mean absolute error in atomization energies versus experimental or high-accuracy reference values, on held-out molecules of first- and second-row elements
  goal: ≤ 1 kcal/mol
- metric: Fraction of held-out molecules where the automatic nodal surface gives an energy within 1 kcal/mol of the best hand-built nodal surface
  goal: ≥ 90% of molecules
- metric: Wall time for one 50-electron molecule with statistical error below 0.5 kcal/mol, one GPU node with four GPUs
  goal: ≤ 24 h
compute: Several CPU and GPU months to build the nodal surface generator and run the held-out set. Each production run takes about a day on a multi-GPU node.
starting_points:
- name: QMCPACK
  url: https://github.com/QMCPACK/qmcpack
  note: Open quantum Monte Carlo code that already runs fixed-node calculations and can host a new nodal generator.
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open code that can supply the mean-field orbitals used to build trial wavefunctions.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Quantum Monte Carlo solves the electron problem by sampling random configurations, and it can reach very high accuracy for molecules. It faces a sign problem: the wavefunctions have regions of positive and negative sign, and the sampling only works if the boundary between them, the nodal surface, is known. In practice the nodal surface comes from a trial wavefunction that a researcher builds by hand.

The problem is to generate good nodal surfaces automatically for a given molecule, using only its structure and a standard orbital calculation. The generated surface must give energies close to those of the best hand-built surfaces on molecules that the method has not seen, and the surface must be usable in a standard quantum Monte Carlo run.

If this works, a chemist could use a high-accuracy stochastic method without an expert designing the trial wavefunction first.

## Why it matters

Groups that benchmark other electronic structure methods need reference energies they trust. On day one, a team building a new density functional could use the automatic workflow to produce reference atomization energies for a set of molecules without hand-tuning each one.

## The benchmark

Status: **needed**.

Reference values come from published fixed-node quantum Monte Carlo energies and experimental atomization energies, collected before the generator is frozen. A held-out set of molecules is chosen once by the benchmark keepers. The harness compares each automatic energy with the reference and with the best hand-built nodal surface, and it times one production run on four GPUs in a single node.

## What exists today

Quantum Monte Carlo with hand-built trial wavefunctions is one of the most accurate methods for small molecules. Automatic trial wavefunctions exist for simple cases, but their nodal surfaces are often worse than expert ones for molecules with many electrons or unusual bonding. Results depend strongly on the choice of nodal surface, and that choice is the main source of error.

## Where to start

Start with small molecules where the best hand-built nodal surfaces are published. Generate a nodal surface from a mean-field calculation and measure how far its energy is from the best one. Add multideterminant expansions or a simple optimization of the surface parameters and check how the error changes. Test transfer by fitting on one set of molecules and evaluating on a held-out set.

## What counts

A submission meets the target if the held-out atomization energies are within 1 kcal/mol and at least 90% of molecules reach the best hand-built energy within 1 kcal/mol, with a 50-electron run in 24 hours or less on one four-GPU node. Partial credit goes to an automatic surface for first-row molecules and to a clear measure of how often it matches the hand-built answer.
