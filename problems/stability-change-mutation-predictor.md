---
id: stability-change-mutation-predictor
title: Stability change from point mutations, with error bars
short: A tool that estimates how much a single change of amino acid makes a protein more or less stable, with an honest margin of error.
field: biology
tags:
- protein stability
- δδg
- mutations
- protein engineering
- machine learning
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Protein engineers could rank candidate mutations before making them, and only test the ones that are likely to keep the protein folded.
target:
- metric: Mean absolute error of ΔΔG vs experimental stability data, held-out proteins with no shared family with training
  goal: ≤ 0.8 kcal/mol
- metric: Spearman correlation of ranked ΔΔG within each protein, held-out proteins
  goal: ≥ 0.6 on average
- metric: Coverage of the 90% prediction interval, held-out mutations
  goal: ≥ 0.85
- metric: Time to score all 19 substitutions at each of 200 positions, one H100 GPU
  goal: ≤ 10 min
compute: Training on public stability data and structure features. A few GPU-days, with one large run for the final model.
starting_points:
- name: Rosetta
  url: https://github.com/RosettaCommons/rosetta
  note: Physics-based stability calculations that serve as a reference for simpler models.
- name: ProteinMPNN
  url: https://github.com/dauparas/ProteinMPNN
  note: Sequence-to-structure models whose outputs can be used as features for stability.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A protein is stable when its folded shape is much more favourable than the unfolded chain. A single amino acid change can push this balance either way. Engineers want to know this change before they make the protein, because each test costs time and money.

The difficulty is that stability data is scarce and noisy. Experiments disagree with one another, and measured values depend on conditions such as temperature and pH. A predictor that looks accurate on a common test set can fail on a new family.

The task is to build an open tool that predicts the change in folding stability for each possible single mutation. It should report honest error bars, and it should not look better than it is on proteins it has not seen.

## Why it matters

Protein engineers making enzymes, antibodies or biosensors, and formulation scientists who need a stable protein. They use it on day one to shortlist mutations for a test panel, dropping changes that the model flags as likely to unfold the protein.

## The benchmark

Status: **needed**.

Use curated experimental stability datasets, and split them by protein family so the test proteins share no close relatives with the training set. Report error, rank correlation and interval coverage on the held-out families. Timing is measured on one H100 for a fixed set of 200 positions with all 19 substitutions each.

## What exists today

Physics-based and machine-learned predictors of stability change exist and are used in practice. Their errors are often around one kcal/mol or more on new proteins, and they struggle with mutations that change the backbone or with conditions far from the training data. Few open tools publish calibrated error bars on held-out families.

## Where to start

Begin with a baseline that uses structure-based features and a gradient-boosted model, and measure it on family-held-out splits. Add features from a protein language model and from a physics-based energy term. Fit the interval with conformal prediction, so that coverage is checked on the test set. Document the datasets and the experimental conditions, since they change the measured numbers.

## What counts

Meeting all targets earns full credit. Partial credit goes to a tool that meets the error and calibration targets, even if the timing target is missed.
