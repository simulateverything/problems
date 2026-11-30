---
id: calibrated-confidence-for-predicted-complexes
title: Confidence scores for predicted protein complexes that mean something
short: A tool that tells a user which predicted protein-pair models are right, with confidence that matches how often they are correct.
field: biology
tags:
- confidence
- calibration
- protein complexes
- structure
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Users of predicted complexes could tell a trustworthy interface from a guess, and skip the time spent on wrong models.
target:
- metric: Expected calibration error, ten bins, for predicted interface correctness on complexes released after the code is frozen, against experimental structures
  goal: ≤ 0.05
- metric: Fraction of truly correct models that appear in the top 20% of the confidence ranking, same blind set
  goal: ≥ 80%
- metric: Time to score one complex, one consumer GPU
  goal: ≤ 10 s
compute: Fitting a calibration layer on a few thousand labelled complexes takes a few CPU-hours. Scoring is cheap.
starting_points:
- name: ColabFold
  url: https://github.com/sokrypton/ColabFold
  note: Open pipeline for predicted complexes, with confidence scores to calibrate.
- name: Protein Data Bank
  url: https://www.rcsb.org
  note: Experimental complexes to label predictions against.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Predicted protein complexes come with confidence scores, and users often read them as the chance the model is right. That reading is often wrong. A score that is high for one kind of interface can be low for another, and a score that looks precise can still mislead when the two proteins have few related sequences.

Checking the scores requires experimental complexes to compare against. Those are few, unevenly spread across protein families, and often different from the typical training data of a predictor. Simple recalibration can fix the average, but it can also hide the cases where the model is confidently wrong.

The problem asks for a tool that takes a predicted complex and its scores, and returns a confidence that matches observed correctness across different kinds of interface. It should say clearly when it does not know, and it should be checked on complexes unlike its calibration set.

## Why it matters

Structural biology labs and drug teams decide which predicted complexes to test based on these scores. On day one, a team would filter a batch of predicted pairs by calibrated confidence and send only the top ones to a binding assay.

## The benchmark

Status: **needed**.

Labels come from experimental complexes in the Protein Data Bank, compared with each predicted model using a standard interface quality measure. Calibration is fitted on complexes deposited before a cut-off date and tested on complexes deposited afterwards. A blind set held by the benchmark keepers gives the final score. The harness reports calibration error, ranking quality, and coverage across interface types. Speed is measured on one consumer GPU.

## What exists today

Predicted complexes from open pipelines come with per-residue and per-pair confidence scores, and these are used widely. Those scores are not calibrated for interface correctness in general, and they vary with sequence depth and interface type. Some groups apply post-hoc recalibration, but published checks tend to use small or related test sets. Calibrated confidence for unseen interface types is still open.

## Where to start

Collect predicted models and experimental references for a wide range of complex types. Use the predictor's own confidence scores, plus sequence depth and interface size, as features. Fit a monotone or isotonic calibration model, with checks per interface type. Report coverage and abstention rates. Test on complexes unlike the fitting set.

## What counts

Full credit needs all three targets on the blind set. Partial credit goes to a calibration that meets the calibration target on the main interface types, with clear abstention on types it has not seen.
