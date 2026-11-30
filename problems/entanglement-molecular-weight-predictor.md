---
id: entanglement-molecular-weight-predictor
title: Predictor of entanglement molecular weight from monomer chemistry
short: A model that estimates how long a polymer chain must be before it tangles, using only the chemical structure of its repeat unit.
field: soft-matter
tags:
- entanglement
- molecular weight
- chemistry
- machine learning
- polymer melt
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: Chemists could judge how a new polymer will flow and toughen before making it, since entanglement sets both.
target:
- metric: Entanglement molecular weight against measured plateau-modulus values for held-out polymers
  goal: ≤ 25 % mean error
- metric: Prediction against measured values for polymers with a different backbone from the training set
  goal: ≤ 40 % error
- metric: Time to predict for one repeat unit, one laptop CPU
  goal: ≤ 1 s
- metric: Licence
  goal: OSI-approved, builds from source
compute: Training uses a published data set and one GPU for a few hours. Prediction runs on a laptop CPU.
starting_points:
- name: RDKit
  url: https://github.com/rdkit/rdkit
  note: Converts repeat-unit structures into the features a model needs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The entanglement molecular weight is the chain length between two tangles in a melt. It sets the plateau modulus, which is the stiffness of a rubbery melt on short time scales, and it links to toughness and flow. It is measured from rheology, and that needs a sample of the polymer first.

A model that reads the repeat-unit chemistry could predict it, but the link is weak and uneven. Stiff backbones and bulky side groups change the value by large factors. Data for many families is small, and measured values depend on how the test was done.

The task is a predictor that takes a repeat-unit structure and returns the entanglement molecular weight, checked on polymers outside its training families. It must give honest uncertainty and be fast enough to screen many candidates.

## Why it matters

Materials designers use entanglement molecular weight to judge toughness and processing before synthesis. On day one, a predictor lets them shortlist monomers for a target stiffness.

## The benchmark

Status: **needed**.

The reference is a published collection of measured plateau moduli and entanglement molecular weights for many polymers, drawn from the literature. The held-out part is a set of polymer families left out of training, including a backbone family not seen in the training set. The harness compares predicted values with the measured ones and reports prediction time on one laptop CPU.

## What exists today

Empirical correlations link entanglement molecular weight to chain stiffness and density, and they work well inside their families. Machine-learned models for related polymer properties exist. Few have been checked on held-out backbone families, and reported errors are often given without uncertainty.

## Where to start

Collect the literature table of measured entanglement molecular weights and their repeat units. Compute a few stiffness and packing descriptors, and fit a simple correlation first. Then train a model on richer features and test on a held-out family. Report the error for each family separately, and flag predictions that fall outside the training chemistry.

## What counts

A predictor meets the target if it passes the held-out error line and the family-transfer line together. Partial credit goes to a predictor that passes the error line for its training families.
