---
id: learned-hydration-free-energy-correction
title: A learned correction for hydration free energies of organic molecules
short: Corrects the fast solvent model that chemists already use, so that the predicted energy of dissolving a neutral organic molecule in water matches measurements.
field: chemistry
tags:
- solvation
- hydration-free-energy
- implicit-solvent
- machine-learning
- correction
difficulty: 26
benchmark: needed
status: open
reviewed: false
unlocks: Chemists could estimate how readily a candidate molecule dissolves in water within minutes, during early design, without running a slow simulation for each one.
target:
- metric: Mean absolute error of hydration free energies vs measured values, held-out neutral organic molecules
  goal: ≤ 0.5 kcal/mol
- metric: Time to correct one molecule of 40 atoms on top of a standard continuum solvent calculation, one laptop CPU
  goal: ≤ 1 minute
compute: Training needs a database of measured hydration free energies and the matching continuum solvent calculations. Corrections run on a laptop.
starting_points:
- name: FreeSolv
  url: https://github.com/MobleyLab/FreeSolv
  note: Public collection of measured and calculated hydration free energies for small organic molecules.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The free energy of hydration measures how much a molecule prefers water to the gas phase. It affects solubility, membrane crossing and how a drug is taken up in the body. Chemists estimate it early in design, when many candidate molecules are on the table.

Fast continuum solvent models give rough values quickly, but their errors are often several kcal/mol. Explicit simulations are more accurate, but they are too slow to run for every candidate.

The task is to build a learned correction that takes a standard continuum solvent result and returns hydration free energies that match measurements, tested on molecules held out from training.

## Why it matters

Medicinal and process chemists use hydration free energies to rank candidates by solubility and permeability. On day one they would use the correction to screen a list of structures before choosing which to synthesise and test.

## The benchmark

Status: **needed**.

Reference data are experimental hydration free energies from a public database of small organic molecules. The benchmark keepers hold out a set of molecules with functional groups not present in the training set. The harness reports the mean absolute error on held-out molecules and the run time on the stated laptop CPU.

## What exists today

Continuum solvent models give hydration free energies that are useful for trends, but errors of a few kcal/mol are common, and they vary by functional group. Explicit-solvent free energy methods are accurate for small molecules, but they take hours per molecule. Learned corrections exist, but they are rarely tested on held-out chemical families.

## Where to start

Begin with one family of neutral molecules, such as simple alcohols and amides, where the experimental values are dense. Compute the continuum solvent energy for each, then fit a correction that depends on the molecular structure. Test on a family left out of training. Compare the errors with the uncorrected continuum result. Report the functional groups where the correction fails.

## What counts

Meets the target if the error and timing lines both hold on held-out molecules. Partial credit goes to a correction that cuts the error of the continuum model by half on held-out molecules, even if it misses 0.5 kcal/mol.
