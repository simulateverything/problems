---
id: plasma-protein-binding-predictor
title: How much of a drug sticks to blood proteins, predicted before testing
short: An open tool that predicts the fraction of a molecule that binds to proteins in blood, which decides how much is free to act.
field: biology
tags:
- plasma protein binding
- admet
- pharmacokinetics
- blood
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Chemists could see how much of a candidate would be free in the blood, and avoid molecules that are almost fully locked up by blood proteins.
target:
- metric: Mean absolute error of the fraction bound, against measured values for molecules released after the code is frozen
  goal: ≤ 0.1 in fraction bound
- metric: Accuracy of the high-binding versus low-binding class, same blind set, against measured values
  goal: ≥ 85%
- metric: Time to predict 100,000 molecules, one 8-core laptop CPU
  goal: ≤ 10 min
compute: Training on public binding datasets takes a few CPU-hours. Predictions run on a laptop.
starting_points:
- name: Therapeutics Data Commons
  url: https://tdcommons.ai
  note: Public collection of ADMET datasets with standard splits.
- name: Chemprop
  url: https://github.com/chemprop/chemprop
  note: Open message passing model, a common baseline for property prediction.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most drugs in the blood stick to proteins, mainly albumin. Only the free part can leave the blood, reach a tissue and act. A molecule that is 99.9 per cent bound can behave very differently from one that is 90 per cent bound, even when the two have the same potency. Predicting this early helps chemists choose which molecules are worth testing.

The binding depends on lipophilicity, charge and shape, and the variation between molecules is large. Measurements come from a few methods, and the numbers can differ by method. Very high binding is hard to measure accurately, so the data are thinner at the extremes.

The problem asks for an open predictor that takes a molecule and returns the fraction bound in plasma, with an error estimate. It should be checked on measurements released after the code was frozen, and it should report its accuracy at the high-binding end separately.

## Why it matters

Pharmacokinetics and medicinal chemistry teams use binding predictions to set the dose range and to choose candidates. On day one, a team would screen a set of candidates and drop ones predicted to be almost fully bound, unless the design is meant to use that.

## The benchmark

Status: **needed**.

Reference values are measured results published in public collections. Training uses public plasma protein binding datasets with the measurement method recorded, such as those in Therapeutics Data Commons. Scoring uses a blind set of measurements released after the predictor was frozen, held back by the benchmark keepers. The harness reports the fraction-bound error, class accuracy, and runtime on one 8-core laptop CPU, with a separate score for molecules above 99 per cent bound.

## What exists today

Open predictors for plasma protein binding exist and are reasonably accurate across the middle of the range. Accuracy is weaker at very high binding, where measurements are less certain, and different measurement methods give different values for the same molecule. Few studies test on data released after training.

## Where to start

Train an ensemble on public binding datasets with the method as a feature, and weight the loss toward the high-binding end. Report the error separately for the two ends of the range. Test on held-out chemical series, and keep the new-data check fixed before tuning. Give a range rather than a point value when the molecule is near the extremes.

## What counts

Full credit needs the error, class and runtime targets on the blind set. Partial credit goes to a predictor that meets the class target and reports its high-binding error honestly.
