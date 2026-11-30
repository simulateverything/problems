---
id: cluster-expansion-ternary-fcc-alloys
title: Automatic cluster expansion for ternary metal alloys with a lattice
short: A method that builds a fast energy model for a three-metal alloy on a crystal lattice, choosing its terms automatically from quantum data.
field: materials
tags:
- cluster-expansion
- alloys
- lattice-models
- dft
- fcc
difficulty: 42
benchmark: needed
status: open
reviewed: false
unlocks: Ordering and mixing in three-metal alloys could be simulated at realistic sizes, so a designer could check which mixtures stay homogeneous before making them.
target:
- metric: Mean absolute error in formation energy against DFT on 300 ordered ternary fcc structures not used in fitting
  goal: ≤ 10 meV per atom
- metric: Predicted order-disorder or miscibility gap for a ternary fcc alloy against measured calorimetry or phase diagram data
  goal: within 50 K
- metric: Wall time to build a fitted model from 200 DFT structures, one 64-core CPU node
  goal: ≤ 24 h
compute: Around 200 DFT calculations of small ordered supercells per system, a few CPU-hours each, plus a few hours of fitting on one node.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: Computes the DFT energies of the ordered supercells used for fitting.
- name: pymatgen
  url: https://github.com/materialsproject/pymatgen
  note: Helps generate ordered supercells and enumerate the decorations of a lattice.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A cluster expansion represents the energy of a metal alloy on a fixed crystal lattice as a sum of terms, one for each pattern of atoms. Once fitted to quantum data, it is cheap enough to run the Monte Carlo sampling needed for phase behaviour. The method is well established for binary alloys, but choosing which patterns to include, and keeping the fit stable, is still done by hand in many groups.

This problem asks for an automatic procedure that builds a cluster expansion for a three-metal fcc alloy. It should choose the terms from quantum data, select the training structures, and check the result on ordered structures it did not see. The model should then reproduce the measured mixing behaviour of the alloy within a stated error.

The difficulty is in the term selection and the risk of overfitting, which give a good fit on the training set but poor predictions elsewhere.

## Why it matters

Alloy designers and computational metallurgists need a fast energy model to study ordering and mixing. On day one they would use the fitted model to estimate the temperature at which a ternary alloy orders or separates, and to pick compositions for experiment.

## The benchmark

Status: **needed**.

Formation energies come from DFT on ordered supercells, with fixed settings. The fit uses 200 structures, and a hidden set of 300 ordered ternary structures generated after the code is frozen is labelled by the benchmark keepers. Measured calorimetry or phase diagram data for one ternary fcc alloy family are the external check. Reference hardware is one 64-core CPU node for fitting, with DFT on the same node type.

## What exists today

Cluster expansion codes such as ATAT and CASM handle binary and some ternary systems, and they are used in many published studies. Term selection and fit validation are often done by expert choice, and published results are usually shown for one system. A fully automatic procedure for ternaries with a hidden test set is not yet standard.

## Where to start

Begin with a binary fcc alloy, and generate ordered structures with a symmetry-aware enumeration. Fit a cluster expansion with a sparse regression, and check it on a held-out set of structures. Extend to a ternary system and the three-body clusters. Use cross-validation to choose the number of terms, and record the error for each choice. Only then compare the predicted phase behaviour with measured data.

## What counts

A solution meets the target if the hidden-set error goal holds and the predicted phase behaviour lies within 50 K of the measured data, with fitting inside the time limit. Partial credit goes to a binary fit that meets the error goal, or to a ternary fit that meets it on structures of up to four atoms.
