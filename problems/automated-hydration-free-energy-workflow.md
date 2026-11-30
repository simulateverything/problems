---
id: automated-hydration-free-energy-workflow
title: Automated explicit-solvent hydration free energies for drug-like molecules
short: Runs a full explicit-water free energy calculation for a new molecule with no manual setup, so that drug-like molecules can be screened in bulk.
field: chemistry
tags:
- hydration-free-energy
- alchemical
- free-energy
- explicit-solvent
- workflow
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Medicinal chemistry teams could compute accurate hydration free energies for every candidate in a design cycle, not only for a few chosen ones.
target:
- metric: Mean absolute error of hydration free energies vs measured values, held-out drug-like molecules
  goal: ≤ 0.8 kcal/mol
- metric: Wall time for one hydration free energy for a 40-atom molecule, one H100 GPU
  goal: ≤ 4 hours
- metric: 'Pass/fail: the workflow runs from a SMILES string with no manual choice of parameters for the molecule'
  goal: 'Yes'
compute: Each calculation runs a series of alchemical windows in a water box, on one GPU. Setup is automated, so the cost is mostly the simulation time.
starting_points:
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: Open-source molecular dynamics toolkit that runs the alchemical windows on GPUs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

An alchemical free energy calculation gradually turns a molecule off in water, and sums the energy cost along the way. It is accurate when it is done carefully, and it is the reference method for many solvation questions. In practice it needs a lot of hand setup: force field choice, charges, and the schedule of windows.

Because of that setup, these calculations are rarely done for the many molecules a design team wants to compare.

The task is to build a workflow that takes a molecule and returns its hydration free energy with no manual steps, accurate on held-out drug-like molecules and fast enough to run in bulk.

## Why it matters

Medicinal chemists comparing candidates by solubility and permeability would use it on day one. It replaces guesses with a calculated value for each candidate, and its results feed directly into later design choices.

## The benchmark

Status: **needed**.

Reference data are measured hydration free energies from the public experimental collection for drug-like molecules. The benchmark keepers hold out a set of molecules not used in tuning the workflow. The harness runs each molecule from its SMILES string and reports the error and the run time on one H100 GPU.

## What exists today

Explicit-solvent alchemical calculations are accurate for many molecules and are supported by several open tools. They need expert setup for each molecule, and the results depend on the force field and the charge model. Automated pipelines exist for some uses, but few are tested on a broad held-out set.

## Where to start

Start with a set of small neutral drug-like molecules with measured values. Automate the setup for these first, including force field assignment and the window schedule. Check convergence by running each calculation twice. Measure the error on the molecules not used in tuning the setup. Record every automated choice, so that failures can be traced.

## What counts

Meets the target if the error, timing and automation lines all hold on held-out molecules. Partial credit goes to a workflow that is automated for neutral molecules and meets the error line there, with the neutral limit stated.
