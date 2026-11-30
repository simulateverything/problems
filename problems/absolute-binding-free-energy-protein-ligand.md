---
id: absolute-binding-free-energy-protein-ligand
title: Absolute binding free energy for protein-ligand pairs, from scratch
short: A method that computes how tightly a single ligand binds a protein without needing a related ligand as a reference.
field: biology
tags:
- absolute binding free energy
- alchemical
- protein-ligand
- free energy
- molecular dynamics
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Potency could be estimated for a new chemical series before any ligand in it has been made, using only the structure of the protein.
target:
- metric: Absolute binding free energy vs experimental values, 25 held-out protein-ligand complexes, not part of the method's development
  goal: RMSE ≤ 1.5 kcal/mol
- metric: Repeat-run spread of the estimate, same complex, five independent runs, one H100 GPU
  goal: ≤ 0.5 kcal/mol
- metric: Wall time per complex, one H100 GPU
  goal: ≤ 24 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: Each complex needs roughly one to two GPU-days. A full validation set needs thousands of GPU-hours.
starting_points:
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: GPU molecular dynamics for the restrained and decoupled states.
- name: OpenFE
  url: https://github.com/OpenFreeEnergy/openfe
  note: A workflow framework for free energy protocols.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Relative free energy calculations compare two ligands and are accurate when the two are close. They cannot say how tightly a single ligand binds on its own. Absolute binding free energy calculations can, but they must remove the ligand from the pocket in a way that keeps the answer correct.

The method is harder because the protein and ligand must be restrained while the ligand is decoupled, and the restraint corrections must be right. Small mistakes in these corrections shift the answer by whole kcal/mol, and the sampling of the bound state is slow.

The task is to build an open absolute binding free energy workflow that gives a value for each complex with an honest error, and that agrees with experiment on held-out complexes to a useful accuracy.

## Why it matters

Drug discovery teams starting a new target, where no ligand pair exists yet to compare. They use it on day one to estimate the potency of a candidate scaffold from its structure, before any analogues are made.

## The benchmark

Status: **needed**.

Use complexes with experimental binding constants, and hold out a set that was not used to tune the protocol. Run each complex five times with different seeds and report the spread. Compare with experiment for accuracy, and time one complex on one H100 GPU.

## What exists today

Absolute binding free energy methods are published and some workflows exist, but they are harder to set up than relative methods. Errors on held-out complexes are often larger than for relative calculations, and the restraint corrections need care. Open, documented protocols with error bars that include run-to-run variation are still uncommon.

## Where to start

Begin with a set of complexes that are well characterised and simple, such as small rigid ligands, and get the restraint corrections right before adding complexity. Check each correction on a test system with a known answer. Run each complex several times with different seeds, and report the spread alongside the mean. Add flexible ligands only after the simple cases are stable.

## What counts

Meeting all targets earns full credit. Partial credit goes to a protocol that meets the accuracy target on a subset of rigid complexes, with the spread reported honestly.
