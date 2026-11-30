---
id: ames-mutagenicity-predictor-fresh-data
title: Predicting whether a molecule is mutagenic, on data it has not seen
short: An open tool that predicts whether a molecule can damage DNA in a standard bacterial test, from its structure alone.
field: biology
tags:
- toxicity
- mutagenicity
- admet
- safety
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Safety teams could screen structures for DNA-damage alerts before synthesis, and focus the animal and bacterial tests on the ones that matter.
target:
- metric: Balanced accuracy on molecules released after the code is frozen, against results of the standard bacterial mutation assay
  goal: ≥ 0.8
- metric: Sensitivity on the mutagenic class in the same blind set, against measured results
  goal: ≥ 0.85
- metric: Time to predict 100,000 molecules, one 8-core laptop CPU
  goal: ≤ 10 min
compute: Training on public mutagenicity datasets takes a few CPU-hours. Predictions run on a laptop.
starting_points:
- name: Therapeutics Data Commons
  url: https://tdcommons.ai
  note: Public collection of toxicity datasets, with standard splits.
- name: RDKit
  url: https://www.rdkit.org
  note: Open toolkit for structure alerts and molecular fingerprints.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Some molecules damage DNA, and that can cause mutations and cancer. The standard bacterial mutation test is a cheap and widely accepted first check, and regulators expect candidates to pass it. Predicting its outcome from structure would let chemists avoid the risky structures before they are made.

Known warning patterns, called structural alerts, catch many mutagens but also flag many harmless molecules. Learned models do better on balance, but the public data are skewed toward well-studied chemistry, and the labels come from an assay with its own false results.

The problem asks for an open predictor that takes a molecule and returns a probability of a positive bacterial mutation test, with the main alerts that drive the result. It should be checked on results released after the code was frozen, and it should say when a molecule is far from the training chemistry.

## Why it matters

Safety assessment and medicinal chemistry teams use these predictions to remove high-risk structures early. On day one, a team would screen a list of candidate structures and send the flagged ones to a closer review before any test is ordered.

## The benchmark

Status: **needed**.

Reference values are measured results published in public collections. Training uses public bacterial mutation datasets, with the labels and source recorded, such as those in Therapeutics Data Commons. Scoring uses a blind set of results released after the predictor was frozen, held back by the benchmark keepers. The harness reports balanced accuracy, sensitivity on the mutagenic class, and runtime on one 8-core laptop CPU, with a check on molecules far from the training set.

## What exists today

Structural alert systems and learned models for mutagenicity are open and widely used. Alerts are sensitive but over-flag, and learned models are more balanced but depend on the chemistry of their training data. Labels from the bacterial assay are noisy, which caps the accuracy any model can reach against it.

## Where to start

Combine public mutagenicity datasets with a set of structural alerts as features, and train a model with an ensemble. Report the alerts that contribute to each prediction. Test on held-out chemical clusters and keep the new-data check fixed in advance. Calibrate the probability so that the high-risk class is well defined.

## What counts

Full credit needs the accuracy, sensitivity and runtime targets on the blind set. Partial credit goes to a predictor that meets the sensitivity target and reports how many harmless molecules it flags, with the alerts shown.
