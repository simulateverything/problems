---
id: permeability-predictor-checked-on-new-assays
title: Predicting whether a drug molecule crosses cell membranes
short: An open tool that predicts how easily a molecule passes through the membranes that line the gut and other tissues.
field: biology
tags:
- permeability
- membranes
- admet
- drug absorption
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Chemists could flag molecules that will not get into cells or the gut before they are made, which narrows the list of candidates for animal studies.
target:
- metric: Mean absolute error of log permeability, against measured values for molecules released after the code is frozen
  goal: ≤ 0.4 log units
- metric: Accuracy of the high-versus-low permeability class, same blind set, against measured values
  goal: ≥ 85%
- metric: Time to predict 100,000 molecules, one 8-core laptop CPU
  goal: ≤ 10 min
compute: Training on public permeability assays takes a few CPU-hours. Predictions run on a laptop.
starting_points:
- name: Therapeutics Data Commons
  url: https://tdcommons.ai
  note: Public collection of ADMET datasets, including permeability, with standard splits.
- name: RDKit
  url: https://www.rdkit.org
  note: Open toolkit for computing the descriptors that most permeability models use.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

For a drug to work by mouth or to reach a target inside a cell, it must cross membranes. Permeability is measured in artificial membranes and in cell layers, and the results guide which molecules move forward. Those assays are quick but still cost time and material for every candidate.

Simple rules based on size, charge and polarity capture the trend, but they miss molecules that cross by unusual routes or that are pumped out again. Different assays give different numbers for the same molecule, so training data from mixed sources can mislead a model.

The problem asks for an open predictor that takes a molecule and returns its permeability, with an error estimate and a class label. It should be checked on assays released after the code was frozen, and it should say when a molecule is likely to be pumped out by a transporter, since the simple model would miss that.

## Why it matters

Drug discovery teams use permeability predictions to decide which molecules to take forward to cell-based tests. On day one, a team would score a candidate list and see which molecules are predicted to cross poorly and need a structural change.

## The benchmark

Status: **needed**.

Reference values are measured results published in public collections. Training uses public permeability datasets, with the assay type recorded, such as those in Therapeutics Data Commons. Scoring uses a blind set of permeability measurements released after the predictor was frozen, held back by the benchmark keepers. The harness reports the error, class accuracy, and runtime on one 8-core laptop CPU, with results split by assay type.

## What exists today

Open permeability predictors exist, including rule-based models and learned models trained on public assays. They capture the general trend, but errors are larger for molecules that use transporters, and assay differences limit how well models transfer between sources. Few are tested on assays released after training.

## Where to start

Combine public permeability datasets with the assay type as a feature, and train a model on physical descriptors plus a learned embedding. Add a separate flag for likely efflux substrates from a public transporter list. Evaluate per assay, and keep the new-data check fixed before the model is tuned.

## What counts

Full credit needs the error, class and runtime targets on the blind set. Partial credit goes to a predictor that meets the class target per assay type and reports its efflux flag honestly.
