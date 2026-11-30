---
id: open-pbpk-uncertainty-simulator
title: Open whole-body drug-level simulator with honest error bars
short: An open model that predicts how much of a drug reaches each organ over time, with error bars that are checked.
field: medicine
tags:
- pharmacokinetics
- pbpk
- drug distribution
- uncertainty
- dosing
difficulty: 38
benchmark: needed
status: open
reviewed: false
unlocks: A small team could check a dosing idea for a group that is hard to study, such as children, in an afternoon.
target:
- metric: Fraction of held-out clinical concentration-time profiles predicted within a factor of 2 of observed values
  goal: ≥ 80%
- metric: Area under the concentration curve (AUC) prediction error vs observed clinical AUC on held-out compounds, geometric mean fold error
  goal: ≤ 1.5-fold
- metric: Coverage of 90% prediction intervals on held-out compounds
  goal: ≥ 85% and ≤ 95%
- metric: Wall time for 1,000 virtual patients, one 8-core laptop CPU
  goal: ≤ 60 s
compute: Mostly CPU work. Building and tuning the model needs a workstation and several weeks of engineering. Data curation is the largest effort.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A physiologically based pharmacokinetic model, or PBPK model, is a map of the body built from organs, blood flow and tissue volumes. It is used to predict how much of a drug reaches each organ over time after a dose. Drug developers and regulators use these models to choose doses for people who cannot easily be studied, such as children or patients with kidney disease.

An area under the concentration curve, or AUC, is the total drug exposure over time. It is a common summary of how much drug a body receives. A prediction is only useful if its error is known, so the model also needs honest uncertainty ranges.

The problem is to build an open, fast model that predicts concentration profiles and AUC for held-out compounds, and whose stated uncertainty ranges cover the observed values about as often as they claim to.

## Why it matters

Pharmacologists and dose-planning teams would use the model on day one to compare dosing schedules for groups that cannot be trialled easily. An open tool with checked uncertainty lets a small team run these checks without a commercial licence.

## The benchmark

Status: **needed**.

Reference data are drug concentration-time profiles and exposure measurements from published clinical studies, collected by the benchmark keepers into a curated set with each source recorded. Compounds are split by chemical family. Benchmark keepers keep a held-out final set of compounds, a blind set never added to the curated data, and score it once. The harness reports the fold errors, the share of profiles within a factor of 2, and the interval coverage, and times 1,000 virtual patients on the stated CPU.

## What exists today

Open PBPK tools exist and are used in drug development, but many need expert setup for each compound. Published models are often judged by whether they fall within a factor of about 2 of observed data, which is a common but loose test. Uncertainty ranges are rarely checked against blind compounds, so their reliability is often unknown.

## Where to start

Begin with a minimal PBPK structure of four or five organs, and fit it to a handful of well-studied compounds. Add uncertainty by sampling physiological parameters from published ranges, then check coverage on held-out compounds. Compare the simple model with a one-compartment baseline to see whether the extra detail earns its cost. Only add organs when the data support them.

## What counts

Meeting the within-factor-of-2 line, the AUC line and the coverage line on held-out compounds within the time limit is a full win. Partial credit for accurate profiles on held-out compounds without calibrated intervals, or for coverage that holds on a single compound family.
