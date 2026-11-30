---
id: open-solubility-predictor-fresh-data
title: Aqueous solubility predictions that hold up on new measurements
short: An open tool that predicts how well a drug-like molecule dissolves in water, checked on measurements made after the tool was built.
field: biology
tags:
- solubility
- admet
- property prediction
- drug-likeness
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Chemists could see the solubility risk of a candidate before it is made, and choose structures that will dissolve in a test assay.
target:
- metric: Mean absolute error of log solubility, against measured values for molecules released after the code is frozen
  goal: ≤ 0.6 log units
- metric: Spearman rank correlation with measured solubility on the same blind set
  goal: ≥ 0.75
- metric: Time to predict 100,000 molecules, one 8-core laptop CPU
  goal: ≤ 10 min
compute: Training on public solubility collections takes a few CPU-hours. Predictions run on a laptop.
starting_points:
- name: Therapeutics Data Commons
  url: https://tdcommons.ai
  note: Public collection of ADMET datasets, including solubility, with standard splits.
- name: Chemprop
  url: https://github.com/chemprop/chemprop
  note: Open message passing model for molecular property prediction, a common baseline.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A drug that does not dissolve cannot be absorbed, and a compound that falls out of solution spoils an assay. Solubility is one of the first properties a chemist checks, and it is often the reason a promising molecule is dropped. Measuring it takes time and material, so a good prediction saves both.

Solubility depends on the crystal packing as well as on the molecule, which a structure alone cannot see. Public datasets are large but mixed, with different measurement methods and conditions. Models often look strong on random splits and then drift on new chemistry or new measurement sources.

The problem asks for an open predictor that takes a molecule and returns its solubility, with a stated error. It should be checked on measurements made after the code was frozen, and it should say when a molecule is outside its training range.

## Why it matters

Med chem and formulation teams use solubility predictions to rank candidates before synthesis or testing. On day one, a team would score a batch of virtual analogues and drop the ones predicted to be poorly soluble.

## The benchmark

Status: **needed**.

Reference values are measured results published in public collections. Training uses public solubility datasets, such as those in Therapeutics Data Commons, with measurement conditions recorded. Scoring uses a blind set of solubility measurements released after the predictor was frozen, held back by the benchmark keepers. The harness reports error, rank correlation, and runtime on one 8-core laptop CPU, and it checks whether errors grow for molecules far from the training set.

## What exists today

Open solubility predictors, including graph neural network and fingerprint-based models, are widely available and give useful rankings. Their errors on new chemistry are typically larger than on random test splits, and the measurement method behind each data point often differs. Few studies are tested on measurements released after the model was built.

## Where to start

Start from a public solubility collection with conditions recorded, and train a message passing model with an ensemble. Add a flag for molecules far from the training set. Test on held-out chemical series, and keep a separate check on any data released after the code is frozen. Report the error by chemical series.

## What counts

Full credit needs the error, rank and runtime targets on the blind set. Partial credit goes to a predictor that meets the rank target and flags the out-of-range molecules, even if the error target is missed.
