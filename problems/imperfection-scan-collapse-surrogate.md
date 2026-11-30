---
id: imperfection-scan-collapse-surrogate
title: A learned surrogate for shell collapse from imperfection scans
short: A fast trained model that reads a 3-D scan of a real shell's surface and estimates the load at which it will collapse.
field: mechanics
tags:
- surrogate-model
- machine-learning
- imperfections
- shells
- collapse
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Quality teams could scan every shell coming off a production line and reject the ones whose shape puts them at risk, before a loaded test.
target:
- metric: Mean absolute error of the predicted collapse load against fine-mesh nonlinear shell runs on a held-out set of imperfection shapes
  goal: ≤ 3 % of the reference load
- metric: Predicted collapse load for measured scans of published test cylinders, against the measured collapse load
  goal: Within 10 % for at least 80 % of cases
- metric: Inference time for one scan, one laptop CPU
  goal: ≤ 1 s
compute: Training needs a few thousand fine-mesh shell runs, which is a few hundred CPU-hours on a cluster. The trained model then runs on a laptop. Most of the effort is in data generation and checking the model's physics.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Real cylinders are not perfect. Their surface has small waves and dents, and the collapse load depends on the exact shape of these imperfections. Measuring the shape of a shell is quick with laser or optical scanners, but turning that shape into a collapse load needs a nonlinear shell analysis, which takes hours.

A trained model could close that gap. Its input would be the imperfection shape, its output the collapse load. Training data would come from many fine-mesh analyses. The difficulty is that a model trained on simulated shapes must still work on real scans, which have noise and gaps, and its predictions must not violate the known behavior of shells, such as the collapse load falling as the imperfection grows.

The ask is a surrogate that predicts collapse loads from scanned imperfections, respects simple mechanical limits, and matches measured collapse loads in published test series.

## Why it matters

Quality and design engineers in aerospace and tank manufacturing would use it on day one. They would scan a batch of shells, get a collapse estimate for each, and flag the outliers for a closer look before a proof test.

## The benchmark

Status: **needed**.

Training shapes come from fine-mesh nonlinear shell runs in a reference code. The held-out set is generated after the model is frozen and is kept by the benchmark keepers. Real test data come from published test series of cylinders with measured scans and collapse loads. The harness reports the mean absolute error on the held-out set, the fraction of test cylinders within 10 %, and the inference time on one reference laptop CPU.

## What exists today

Machine-learned surrogates for buckling have been studied in research papers, usually on small sets of simulated shapes. Simpler design rules remain the standard in practice. Those rules are conservative and do not use the measured shape. The gap is a surrogate that is trained on physics-based runs, checked on held-out shapes, and tested on measured scans.

## Where to start

Start with a set of imperfection shapes built from the first few buckling modes, with fine-mesh collapse loads from a reference code. Train a small model on these, then check it on held-out shapes. Add simple physical checks, such as monotonic decrease of collapse load with imperfection amplitude, as penalty terms. Finally test on the scanned shapes from published cylinders. Report the cases where the model fails, because those tell users where it can be trusted.

## What counts

Meeting the target needs all three lines together. Partial credit goes to a model that meets the held-out error line on simulated shapes, and to one that respects the monotonic physical check on scanned shapes.
