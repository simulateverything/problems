---
id: calibrated-residue-confidence-scores
title: Per-residue confidence scores that match real errors
short: A way to tell, for each part of a predicted protein shape, how much to trust it, with scores that match the errors seen in experiments.
field: biology
tags:
- protein structure
- uncertainty
- calibration
- confidence score
- machine learning
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: A user could see which parts of a predicted model to trust, and which to ignore, without needing to know the internals of the predictor.
target:
- metric: Expected calibration error of per-residue confidence vs observed Cα deviation from experimental structures, held-out proteins released after the training cutoff
  goal: ≤ 0.05
- metric: 'Ranking quality: area under the ROC curve for separating residues within 2 Å of experiment from those beyond 4 Å'
  goal: ≥ 0.85
- metric: Extra wall time added to a single prediction, one H100 GPU
  goal: ≤ 5%
compute: Fitting a calibration layer on top of an existing predictor's outputs. A few GPU-days, mostly to run the predictor on the calibration set.
starting_points:
- name: AlphaFold
  url: https://github.com/google-deepmind/alphafold
  note: Produces per-residue confidence values that are a natural baseline to calibrate.
- name: Foldseek
  url: https://github.com/steineggerlab/foldseek
  note: Fast structure comparison, useful for building a non-redundant evaluation set.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Modern structure predictors give each residue a confidence score. These scores are useful, but they were not built to match real errors. A score of 80 on one tool may mean something quite different from the same score on another, and the scores often look too confident on unusual folds.

The difficulty is that true errors are measured against experimental structures, which are themselves uncertain. Calibration also has to hold for proteins unlike those used in training, where the predictor is most likely to be wrong.

The task is to build a confidence layer that maps raw model outputs to a probability that a residue lies within a stated distance of its true position. It should be honest on new proteins and add almost no time to a prediction.

## Why it matters

Researchers who use predicted structures in drug design, mutation planning or teaching. They use it on day one to decide which parts of a model to show, to drop, or to re-check with another method, rather than trusting a single colour-coded map.

## The benchmark

Status: **needed**.

Build a calibration set from experimentally solved structures released after the predictor's training cutoff, and split it by fold family so that the test set shares no close relatives with the calibration set. Run the predictor once per target, then score each residue's true deviation after optimal superposition. Report calibration error and ranking quality on the held-out families, timing on one H100.

## What exists today

Predictors already output per-residue scores, and these are used widely, but studies show they are often over-confident for some fold types and disordered regions. Post-hoc calibration has been tried in small form, but there is no widely adopted open calibrator that is checked across fold families and kept up to date with each new predictor release.

## Where to start

Start with a simple isotonic or temperature-scaling calibration on the existing per-residue scores, and measure the error before adding anything else. Stratify the calibration set by fold class and by the length of the protein. Add features that the predictor already computes, such as predicted aligned error or local geometry, and test whether they help on families not used for fitting. Publish the calibration map and the code together, so others can re-run it.

## What counts

Meeting all targets earns full credit. Partial credit goes to a calibrator that meets the calibration target on held-out families, even if the ranking target is missed.
