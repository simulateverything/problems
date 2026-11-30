---
id: fast-atomic-charges-matching-quantum-potential
title: Fast atomic charges that reproduce the quantum electrostatic potential
short: A quick way to assign partial charges to the atoms of a protein or drug, so that the electric field around the molecule matches a quantum calculation.
field: biology
tags:
- atomic charges
- electrostatic potential
- force field
- quantum chemistry
- parametrisation
difficulty: 38
benchmark: needed
status: open
reviewed: false
unlocks: New molecules and modified proteins could be given accurate charges in minutes, without a separate quantum calculation for each one.
target:
- metric: Relative root-mean-square error of the electrostatic potential on the molecular surface vs quantum chemistry, 300 held-out molecules and residues
  goal: ≤ 10%
- metric: Dipole moment error vs quantum chemistry, same set
  goal: ≤ 0.1 D, median
- metric: Time per molecule of 60 heavy atoms, one 8-core CPU
  goal: ≤ 5 s
- metric: Licence
  goal: OSI-approved, builds from source
compute: Quantum chemistry for a few thousand reference molecules, a few CPU-core-months. Development needs a laptop.
starting_points:
- name: OpenFF toolkit
  url: https://github.com/openforcefield/openff-toolkit
  note: Handles charge assignment and parameter workflows for drug-like molecules.
- name: RDKit
  url: https://github.com/rdkit/rdkit
  note: Provides molecule handling and conformer generation for the reference set.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Simulations represent each atom by a partial charge. The charges determine how the molecule feels its surroundings, and they shape binding and folding. The gold standard is to fit them to the electrostatic potential from quantum chemistry, but that is slow, and each new molecule needs its own calculation.

Fast methods exist, and they are often good on average. Their errors are larger on unusual chemistry, and their charges can change with the conformation in ways that the force field does not expect. A tool that is fast but wrong on the molecules that matter is not useful.

The task is to build an open, fast charge model that reproduces the quantum electrostatic potential for drug-like molecules and protein residues, and that stays accurate on held-out chemistry.

## Why it matters

Force field builders and drug designers who need charges for new ligands or modified residues. They use it on day one to set up a batch of molecules in minutes, instead of running a quantum calculation for each one.

## The benchmark

Status: **needed**.

Use quantum electrostatic potentials computed on a fixed protocol for a set of drug-like molecules and protein residues, and hold out a set of molecules that was not used to fit the model. Compare the potentials on the molecular surface and the dipole moments with the quantum references. Time one 60-heavy-atom molecule on one CPU node.

## What exists today

Fast charge methods are used in many simulation workflows. Their agreement with quantum potentials is good on common chemistry and weaker on unusual groups and charged molecules. Machine-learned charge models have also been proposed, but open models with documented accuracy on held-out chemistry are less common.

## Where to start

Compute the reference potentials for a training set and a held-out set, with a fixed quantum protocol. Fit a charge model on the training set and measure the error on the held-out molecules by functional group. Add conformer dependence only if it reduces the error on held-out data. Publish the reference set and the model, so the test can be repeated.

## What counts

Meeting all targets earns full credit. Partial credit goes to a model that meets the potential-error target on held-out molecules, even if the dipole target is missed.
