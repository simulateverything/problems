---
id: learned-model-in-the-loop-ensemble-assimilation
title: Ensemble data assimilation with a learned forecast model
short: Run a full ensemble data assimilation cycle with a trained forecast model in place of the physics model, so many members are cheap.
field: climate
tags:
- data assimilation
- ensemble
- machine learning
- forecast model
- surrogate
difficulty: 75
benchmark: needed
status: open
reviewed: false
unlocks: Assimilation could use hundreds of members on a single GPU, giving better uncertainty for every analysis.
target:
- metric: Analysis RMSE at held-out radiosondes, temperature and wind, vs the physics-model ensemble analysis
  goal: ≤ 1.05×
- metric: Forecast skill at a 5-day lead vs the physics-model ensemble, held-out months, anomaly correlation, one H100 GPU
  goal: ≥ 0.95×
- metric: Wall time for one 6-hour analysis cycle with 200 members, one H100 GPU
  goal: ≤ 5 min
compute: Training data from a full model, many GPU-weeks. Cycles run on a single GPU node.
starting_points:
- name: ERA5
  url: https://cds.climate.copernicus.eu
  note: A reanalysis used to check analyses and to train learned forecast models.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

An ensemble assimilation cycle needs many model runs, one per member, for every analysis. For a global model, this is the largest cost, and it limits the number of members. Learned forecast models run much faster, so a larger ensemble becomes affordable.

But the assimilation's answer is only as good as the forecast model behind it. A learned model that is accurate on average can still lose the small-scale structure that the observations need. Its errors also do not necessarily look like the physics model's errors, which matters for how the ensemble spread is used.

This problem asks for an ensemble assimilation system that uses a trained forecast model in every cycle, and gives analyses and forecasts as good as the physics-model ensemble on held-out months.

## Why it matters

Large ensembles give better estimates of uncertainty, and better analyses for rare events. A cheap forecast model would let forecast centres and research groups use far more members than they can run with the physics model today.

## The benchmark

Status: **needed**.

The reference is the analysis and forecast from a physics-model ensemble of the same size, run on the same observations. Months held out from training are kept back by the benchmark keepers, and a further period is generated after the code is frozen. Analyses are scored against held-out radiosondes, and forecasts against reanalysis.

The harness reports analysis RMSE, forecast skill at five days, and the wall time for one 6-hour cycle with 200 members on one H100 GPU.

## What exists today

Learned global forecast models now match or approach physics-based forecasts for many variables at medium range. They have been used to produce ensembles, but few have been used inside a full assimilation cycle with observations and held-out verification. Problems include error growth over the cycle, lost small-scale structure, and the link between the learned model's errors and the assimilation's error covariances.

## Where to start

Start with a small ensemble and a single month. Use the learned model as the forecast step in a simple ensemble Kalman cycle. Check the analyses and the forecast skill against the physics-model ensemble. Add inflation or stochastic noise where spread is too small. Scale the ensemble size only after the small test passes, and test on held-out months.

## What counts

Meeting all three targets is a full solution. An ensemble that matches the analysis but loses skill at five days earns partial credit for the analysis and runtime targets.
