---
id: ocean-biogeochemistry-emulator
title: A fast learned stand-in for an ocean carbon model
short: A trained model that predicts the output of a full ocean carbon and nutrient simulation at a small fraction of the cost.
field: climate
tags:
- ocean biogeochemistry
- emulator
- machine learning
- carbon cycle
- surrogate
difficulty: 66
benchmark: needed
status: open
reviewed: false
unlocks: Scenario studies of ocean carbon, nutrients and oxygen could run hundreds of experiments, instead of a few.
target:
- metric: Surface and subsurface DIC, nutrients and oxygen vs the full model under a held-out scenario, RMSE relative to the model's own variability
  goal: ≤ 10%
- metric: Drift in global carbon and nitrogen budgets over 100 emulated years
  goal: ≤ 0.1% of the total
- metric: Wall time per simulated decade, one H100 GPU compared with one 64-core CPU node running the full model
  goal: ≥ 100× faster
compute: Generating training data from the full model takes many CPU-node-months. Training takes GPU-days.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Ocean carbon and ecosystem models are expensive. A single long run can take weeks on a large cluster, and scenario studies need many of them. An emulator is a trained model that learns to produce the same outputs much faster. Learned emulators already work well for weather and for some atmospheric variables.

Ocean biogeochemistry is harder. It has many coupled tracers, the budgets must close, and errors tend to grow over long runs as small biases accumulate. An emulator that looks good over one year can drift badly over a century.

This problem asks for an emulator of a full set of ocean carbon and nutrient tracers that keeps the budgets closed and stays accurate over long runs under scenarios it was not trained on.

## Why it matters

Teams studying how the ocean will take up carbon, and how oxygen and nutrients will change, need many scenario runs. An emulator would let them explore a range of futures and uncertain inputs, and check the full model only at a few points.

## The benchmark

Status: **needed**.

The reference is held-out simulation years from the full ocean biogeochemistry model, under a scenario not used for training. The emulator is run for decades and compared with the full model after each decade, including the budgets. The benchmark keepers generate the held-out scenario from the frozen full model.

The harness reports tracer errors relative to model variability, budget drift, and wall time per simulated decade on one H100 GPU and on one 64-core CPU node running the full model.

## What exists today

Learned emulators exist for atmosphere and weather, and some groups have emulated individual ocean biogeochemical tracers. Emulating a full set of coupled tracers, with budgets closed, over long runs and under scenarios outside the training data, is much less developed. Long-run drift is a common failure, and it is often not reported.

## Where to start

Pick the output variables and a small set of training scenarios. Predict the change over one time step, not the full field, and enforce the budgets with a projection step. Train over several steps at once, so the model learns to stay stable. Test on a held-out scenario and check the budgets at each decade. Report drift as well as one-year errors.

## What counts

Meeting all three targets is a full solution. An emulator that matches one-year errors but drifts over a century earns partial credit for the speed target only.
