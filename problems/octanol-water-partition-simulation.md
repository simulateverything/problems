---
id: octanol-water-partition-simulation
title: Octanol-water partition coefficients from simulated free energies
short: Predicts how a molecule divides itself between oil-like and water-like liquids, a key measure of whether a drug can cross cell membranes.
field: chemistry
tags:
- logp
- partition-coefficient
- free-energy
- solvation
- drug-design
difficulty: 52
benchmark: needed
status: open
reviewed: false
unlocks: Drug designers could check the lipophilicity of a candidate from simulation for molecules where empirical estimates are unreliable.
target:
- metric: Mean absolute error of log P vs measured octanol-water values, held-out drug-like molecules
  goal: ≤ 0.5 log units
- metric: Wall time for one log P calculation for a 40-atom molecule, one H100 GPU
  goal: ≤ 1 day
- metric: 'Pass/fail: method gives a value for molecules with charged or ionisable groups at a stated pH'
  goal: 'Yes'
compute: Needs free energy calculations of transfer between the two liquids, with an explicit or well-validated implicit model of each solvent. A day on one GPU is a realistic scale.
starting_points:
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: Open-source molecular dynamics toolkit that can run the solvent simulations needed.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The octanol-water partition coefficient, log P, measures how strongly a molecule prefers an oil-like phase to water. It is one of the most used numbers in drug design, because it predicts how easily a molecule crosses membranes and how it is distributed in the body.

Empirical estimates of log P are fast and often good for common groups. They are weak for unusual structures, and they say little about ionisable molecules, whose behaviour depends on pH.

The task is to build a simulation method that predicts log P from free energies of transfer, with error stated on held-out molecules, and that handles ionisable groups at a stated pH.

## Why it matters

Medicinal chemists use log P to decide whether a candidate is too greasy or too polar. On day one they would use the method to check candidates that the empirical estimate handles poorly.

## The benchmark

Status: **needed**.

Reference data are measured octanol-water partition coefficients from public chemistry databases and the published literature, for drug-like molecules. The benchmark keepers hold out a set of molecules not used in tuning, including ionisable ones. The harness reports log P error on held-out molecules and run time on the stated GPU.

## What exists today

Empirical and fragment-based log P predictors are fast and widely used, and they are accurate for many common groups. Simulation-based transfer free energies are less common, and they need careful solvent models and convergence checks. Few open tools provide a tested workflow with ionisable groups.

## Where to start

Begin with neutral small molecules that have well-measured log P values. Compute the transfer free energy with a validated solvent model, and check convergence by running in both directions. Then add molecules with groups such as amines and carboxylic acids, and report the pH choices. Test on molecules held out from the first tuning.

## What counts

Meets the target if the error, timing and ionisable-group lines all hold on held-out molecules. Partial credit goes to a method that meets the error line for neutral molecules only, stated clearly.
