---
id: ml-potential-across-periodic-table-molecules
title: One learned potential for molecules across the periodic table
short: A single learned model that gives accurate energies for molecules made of most of the periodic table, without retraining for each element.
field: chemistry
tags:
- periodic table
- machine learning potential
- transferability
- molecules
- universal potential
difficulty: 85
benchmark: needed
status: open
reviewed: false
unlocks: A single model could give near-quantum energies for almost any molecule a chemist draws, which would change the default workflow for new chemistry.
target:
- metric: Mean absolute error in energies versus CCSD(T) or a comparable high-level reference, on held-out molecules containing elements from at least 60 of the first 86 elements
  goal: ≤ 2 kcal/mol
- metric: Mean absolute error in forces versus the same reference, on held-out geometries of molecules with elements outside the training set
  goal: ≤ 3 kcal/mol/Å
- metric: Time for one energy and force evaluation of a 50-atom molecule, one H100 GPU
  goal: ≤ 20 ms
compute: Several CPU-years to generate reference data across elements, and GPU-months to train a large model. The reference data is the main cost.
starting_points:
- name: MACE
  url: https://github.com/ACEsuit/mace
  note: Open learned potential framework that has been used for multi-element training, a base for a wider model.
- name: DeePMD-kit
  url: https://github.com/deepmodeling/deepmd-kit
  note: Open learned potential code that supports multi-element training and can be compared against.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Learned potentials are usually built for a handful of elements. Each new element needs its own training data, and the model often fails when it meets a chemistry it did not see. A chemist working on a new element or an unusual ligand must either retrain the model or fall back on a method that is slower and less accurate.

The problem is to build one learned potential for molecules across most of the periodic table, trained on coupled cluster or similar high-level data, that gives accurate energies and forces on held-out molecules containing elements it never saw in training. The model must be fast enough for routine use and must keep its accuracy for the common elements.

A single model of this kind would make quantum-level energies available for a wide range of chemistry without a new training effort each time.

## Why it matters

Chemists working across organic, inorganic and materials chemistry need one tool that covers their whole project. On day one, a team exploring a series of new metal complexes could get energies and forces for every candidate without building a new model for each metal.

## The benchmark

Status: **needed**.

Reference energies and forces come from high-level calculations on held-out molecules, generated before the model is frozen. A held-out set containing elements absent from training is chosen once by the benchmark keepers and never used for tuning. The harness reports energy and force errors on the held-out set, including the element-transfer subset, and times one evaluation of a 50-atom molecule on one H100 GPU.

## What exists today

Universal learned potentials for solids and for organic molecules exist, and some cover many elements. Their accuracy for molecules is usually lower than for specialized models, and their errors on elements that were rare in training are large. Most published models are validated on energies, with fewer checks on forces.

## Where to start

Begin with a set of about ten elements and build a multi-element model with shared representations. Measure the transfer error by holding out one element at a time. Then increase the element set and the reference level, and watch which elements cause the most error. Use the held-out transfer test to decide which data to add, not the training error.

## What counts

A submission meets the target if held-out energies are at or below 2 kcal/mol across at least 60 elements, forces are at or below 3 kcal/mol/Å on the transfer subset, and a 50-atom evaluation takes 20 ms or less on one H100. Partial credit goes to a model that covers 20 or more elements with held-out accuracy and to a per-element transfer table.
