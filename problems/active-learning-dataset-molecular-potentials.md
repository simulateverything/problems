---
id: active-learning-dataset-molecular-potentials
title: Active learning for building molecular training sets
short: A method that chooses which molecular structures to compute next, so that a learned potential needs fewer expensive reference calculations.
field: chemistry
tags:
- active learning
- machine learning potential
- training data
- molecules
- sampling
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: A team could build an accurate learned potential for a new molecule family with a fraction of the reference calculations, so a small budget goes further.
target:
- metric: Number of reference coupled cluster calculations needed to reach a target error on held-out geometries, compared with random sampling of the same configuration space
  goal: ≤ 30% of the random-sampling count
- metric: Mean absolute error in energies versus CCSD(T) on held-out geometries, for the model trained with the selected set
  goal: ≤ 0.5 kcal/mol
- metric: Wall time for the selection step over 10⁵ candidate geometries, one 32-core CPU node
  goal: ≤ 2 h
compute: Coupled cluster references dominate the cost. The selection step itself is cheap compared with generating the reference data.
starting_points:
- name: ASE
  url: https://gitlab.com/ase/ase
  note: Open Python library for generating and managing molecular configurations for training.
- name: TorchANI
  url: https://github.com/aiqm/torchani
  note: Open learned potential library for organic molecules, a practical model for testing the selection.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Training a learned potential needs reference energies for many molecular structures, and each reference from coupled cluster can cost hours. Many structures are redundant, and random sampling often spends most of the budget on easy geometries and too little on the rare ones that matter. Choosing the next structure carefully can cut the cost sharply.

The problem is to build an active learning method that picks the most informative structures from a large pool of candidates, using the model's own uncertainty or a similar signal, and that reaches a target error with a much smaller reference budget than random sampling. The method must not bias the training set toward structures that are easy to label but unimportant for dynamics.

A reliable sampler would make high-accuracy potentials affordable for new molecule families.

## Why it matters

Teams that want a learned potential for a new molecule, such as a reactive intermediate or an unusual ligand, rarely have the budget for thousands of reference calculations. On day one, a group could spend a fixed budget of two hundred reference points and still reach the accuracy target.

## The benchmark

Status: **needed**.

Reference energies come from coupled cluster calculations on a pool of candidate geometries generated before the method is frozen. A held-out set of geometries from long molecular dynamics runs is chosen once by the benchmark keepers and never used for selection. The harness counts the reference calculations needed to reach the target and reports errors on the held-out set, with selection timing on one 32-core CPU node.

## What exists today

Active learning is common in learned potential work, and uncertainty-based selection is the usual approach. Its gains over random sampling vary widely, and selection can drift toward geometries that are rare in dynamics. Few studies report the number of reference calculations saved at a fixed accuracy for molecules.

## Where to start

Start with a small molecule and a pool of geometries from a cheap method. Train a model on a random subset and measure its error on a held-out set. Add a selection rule based on model disagreement, and compare the reference count needed for the same error. Check that the selected set still covers the geometries visited by dynamics.

## What counts

A submission meets the target if the selected set reaches 0.5 kcal/mol on held-out geometries with at most 30% of the random-sampling reference count, and selection over 10⁵ candidates takes under 2 hours on one 32-core node. Partial credit goes to a selection rule that saves at least 30% of references on one molecule and to a coverage check against dynamics.
