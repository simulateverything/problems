---
id: ml-potential-organic-molecule-conformers
title: Machine-learned energies for organic molecule conformers
short: A fast learned model that gives quantum-level energies for the shapes of ordinary organic molecules, good enough to sort conformers.
field: chemistry
tags:
- machine learning potential
- conformers
- organic molecules
- energies
- force field
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Conformer searches for drug-like molecules could be run with near-quantum energies on a laptop, replacing crude force fields for ranking shapes.
target:
- metric: Mean absolute error in conformer energy differences versus coupled cluster CCSD(T) single points, on held-out geometries of C, H, N, O, F molecules with up to 30 heavy atoms
  goal: ≤ 0.5 kcal/mol
- metric: Mean absolute error in forces versus the same reference, on held-out geometries
  goal: ≤ 1 kcal/mol/Å
- metric: Time for one energy and force evaluation of a 50-atom molecule, a laptop CPU
  goal: ≤ 0.05 s
compute: A few CPU-weeks to generate coupled cluster reference data and a few days of GPU training. Inference is cheap enough for a laptop.
starting_points:
- name: TorchANI
  url: https://github.com/aiqm/torchani
  note: Open machine-learned potential library for organic molecules, a practical base to test against.
- name: ASE
  url: https://gitlab.com/ase/ase
  note: Open Python library for running geometry searches and comparing energies with a learned model.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Finding the shape a flexible molecule prefers means comparing the energies of many conformers. Classical force fields are fast but often rank conformers wrongly, and quantum methods are accurate but too slow to score thousands of shapes. A learned model trained on high-accuracy energies could sit between the two.

The problem is to build a learned potential for ordinary organic molecules that ranks conformers with errors close to coupled cluster on held-out geometries. The model must be smooth enough to give stable forces and must cover the common elements of drug-like molecules.

Such a model would let chemists sort conformers with near-quantum energies in seconds rather than hours.

## Why it matters

Medicinal chemists need to know which shape a candidate molecule adopts when it binds a protein. On day one, a team could rank a library of conformers for a lead molecule and choose which shapes to pass to docking or to a quantum calculation.

## The benchmark

Status: **needed**.

Reference energies and forces come from coupled cluster CCSD(T) single points on conformers generated before training is frozen. A held-out set of molecules and geometries is chosen once by the benchmark keepers and never shown to the model. The harness reports energy-difference and force errors on that set and times one evaluation of a 50-atom molecule on a laptop CPU.

## What exists today

Several learned potentials for organic molecules are available, and they reach errors of about a kcal/mol for common conformers when tested on similar molecules. Their accuracy drops for unusual functional groups and for conformers far from the training set. Force fields remain much faster but are often less accurate for ranking.

## Where to start

Begin with a published learned potential and test its conformer energy differences against coupled cluster on a held-out set of small molecules. Identify the functional groups where it fails and add reference data for those. Retrain with a loss that weights conformer energy differences directly, not just total energies. Check the cost on a laptop CPU as the model grows.

## What counts

A submission meets the target if held-out conformer energy errors are at or below 0.5 kcal/mol, force errors at or below 1 kcal/mol/Å, and a 50-atom evaluation takes 0.05 seconds or less on a laptop CPU. Partial credit goes to a model that meets the target on a single element set and to a documented failure list for functional groups.
