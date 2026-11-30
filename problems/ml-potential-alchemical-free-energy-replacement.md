---
id: ml-potential-alchemical-free-energy-replacement
title: Alchemical free energies with a learned potential at lower cost
short: A way to estimate how much tighter one drug binds than another, using a machine-learned energy model in place of the usual force field.
field: biology
tags:
- free energy
- machine learning potential
- alchemical
- drug binding
- molecular dynamics
difficulty: 78
benchmark: needed
status: open
reviewed: false
unlocks: Binding strength could be predicted with a learned energy model that handles chemistry the force field misses, such as strained or unusual ligands.
target:
- metric: Relative binding free energy RMSE vs experimental affinities, 15 held-out protein-ligand series, same series for the reference method
  goal: ≤ 1.0 kcal/mol
- metric: Cost per ligand pair, one H100 GPU, including the learned-potential runs
  goal: ≤ 1 GPU-hour
- metric: Agreement with a reference relative free energy method on 30 held-out pairs, same protein and sampling
  goal: RMSE ≤ 0.8 kcal/mol
- metric: Licence
  goal: OSI-approved, weights and code public
compute: Training a learned potential on quantum chemistry data costs thousands of GPU-hours. Each free energy run after that needs a few GPU-hours.
starting_points:
- name: MACE
  url: https://github.com/ACEsuit/mace
  note: A machine-learned potential for molecules, a base for ligand energies.
- name: TorchANI
  url: https://github.com/aiqm/torchani
  note: A learned potential for organic molecules with a GPU implementation.
- name: OpenMM
  url: https://github.com/openmm/openmm
  note: GPU molecular dynamics used to run the sampling.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Force fields are fast but fixed. Their parameters for drug-like molecules are often approximate, and the errors can shift a predicted binding strength by a lot. A learned potential, trained on quantum chemistry data, can describe the ligand more accurately, but running it for every step of a free energy path is expensive.

The challenge is to get the accuracy of the learned model at a cost that is close to a force field. Mixing the two in one simulation, and keeping the sampling stable, adds risk, and the free energy estimates are sensitive to small errors.

The task is to build an open workflow that uses a learned potential for the ligand inside a protein pocket, and to show that its relative binding free energies meet a reference method at a cost near one GPU-hour per pair.

## Why it matters

Drug designers who need relative potency for a large set of analogues, and teams that already run force-field free energies and want to test where they fail. They use it on day one to check the cases where the force field is least reliable.

## The benchmark

Status: **needed**.

Use protein-ligand series with experimental affinities, and hold out whole series that are absent from the potential's training data. Compare the predicted differences with a reference relative free energy method run on the same pairs with the same sampling. Report error against experiment and against the reference, and time one pair on one H100.

## What exists today

Learned potentials for small molecules are accurate on isolated molecules, and some have been applied to ligands in pockets. Their cost per step is higher than a force field, and free energy runs with them are still rare. Errors on new series and the stability of long runs are less well documented than the accuracy on molecules in vacuum.

## Where to start

Begin with a small set of ligand pairs where the force field and the reference method disagree, and test the learned potential on the ligand energies alone first. Use a mixed setup that treats only the ligand with the learned model, and check the energy conservation of the run. Add the free energy calculation after the sampling is stable. Report the held-out series with their names and sizes, so the results can be checked.

## What counts

Meeting all targets earns full credit. Partial credit goes to a workflow that meets the agreement target on held-out pairs at a higher cost, or that meets the cost target on a smaller set of series.
