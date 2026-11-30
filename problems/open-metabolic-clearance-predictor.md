---
id: open-metabolic-clearance-predictor
title: Predicting how fast the liver clears a drug molecule
short: An open tool that predicts how quickly liver enzymes break down a molecule, using data from fresh liver tests.
field: biology
tags:
- metabolic stability
- clearance
- liver
- admet
difficulty: 38
benchmark: needed
status: open
reviewed: false
unlocks: Chemists could see which parts of a molecule the liver is likely to break down, and change those parts before the molecule goes into animals.
target:
- metric: Mean absolute error of log intrinsic clearance, against measured values for molecules released after the code is frozen
  goal: ≤ 0.4 log units
- metric: Accuracy of predicting the metabolically unstable class, same blind set, against liver test results
  goal: ≥ 80%
- metric: Time to predict 100,000 molecules, one 8-core laptop CPU
  goal: ≤ 10 min
compute: Training on public clearance datasets takes a few CPU-hours. Predictions run on a laptop.
starting_points:
- name: Therapeutics Data Commons
  url: https://tdcommons.ai
  note: Public collection of ADMET datasets, including clearance, with standard splits.
- name: RDKit
  url: https://www.rdkit.org
  note: Open toolkit for handling molecules and computing site features.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The liver breaks down most drugs, mainly through a family of enzymes that add oxygen to specific parts of a molecule. If a drug is cleared too fast, it does not last long enough to work. If it is cleared too slowly, it can build up and cause harm. Liver tests in the lab measure this, but they take time and need careful handling.

The main difficulty is that the enzymes act on specific sites, and those sites depend on the shape of the molecule as well as its chemistry. A simple rule about lipophilicity captures part of the trend, but misses cases where a small change moves the site. Different liver preparations also give different numbers for the same molecule.

The problem asks for an open predictor that takes a molecule and returns its clearance and the most likely sites of breakdown. It should be checked on liver test results released after the code was frozen, and it should say which predictions depend on the choice of liver preparation.

## Why it matters

Medicinal chemistry and pharmacokinetics teams use clearance predictions to choose which molecules to test in liver preparations or in animals. On day one, a team would rank its analogues by predicted clearance and pick the ones to test first.

## The benchmark

Status: **needed**.

Reference values are measured results published in public collections. Training uses public clearance datasets with the liver preparation recorded, such as those in Therapeutics Data Commons. Scoring uses a blind set of liver test results released after the predictor was frozen, held back by the benchmark keepers. The harness reports clearance error, class accuracy, and runtime on one 8-core laptop CPU, split by liver preparation type.

## What exists today

Open clearance predictors exist, including learned models on public liver data and rule-based models for common sites. They capture the broad trend, but site predictions are less reliable than the overall rate, and results differ between liver preparations. Few studies test on data released after the model was built.

## Where to start

Train a model on public clearance data with the liver preparation as a feature, and add site-of-metabolism features from a rule set. Report the predicted sites with scores. Hold out chemical series in all tests, and keep a fixed new-data check. Show separately how the predictions change between preparations.

## What counts

Full credit needs the error, class accuracy and runtime targets on the blind set. Partial credit goes to a predictor that meets the class target and reports the site predictions with their uncertainty.
