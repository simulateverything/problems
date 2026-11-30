---
id: learned-medium-range-forecaster-small-budget
title: An open medium-range forecaster trained on a small compute budget
short: A trained global weather forecaster, built openly, that reaches the skill of the leading learned models at three days on a modest GPU budget.
field: climate
tags:
- weather forecasting
- machine learning
- global model
- compute budget
- reanalysis
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Universities and national services could train and adapt their own global forecasters, without a large industrial cluster.
target:
- metric: 500 hPa geopotential RMSE at lead time of three days, held-out 2020 to 2022, vs ERA5
  goal: ≤ the RMSE of GraphCast on the same test set
- metric: Training time for the full model from scratch, 8 H100 GPUs
  goal: ≤ 3 days
- metric: Forecast time for 10 days at 0.25°, one H100 GPU
  goal: ≤ 1 min
compute: Eight H100 GPUs for a few days per training run, and a few weeks of development time.
starting_points:
- name: GraphCast
  url: https://github.com/google-deepmind/graphcast
  note: The open reference for learned medium-range forecasting, the skill target to match.
- name: WeatherBench 2
  url: https://github.com/google-research/weatherbench2
  note: An open evaluation framework for learned forecasts against ERA5.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Learned global weather forecasters now give skilful forecasts several days ahead, at a small fraction of the cost of a physics-based model run. Several of them were trained on large reanalysis archives with large compute budgets. That makes them hard for smaller groups to reproduce or adapt.

The question is how much of the skill depends on compute. Training choices such as the architecture, the loss, the number of steps and the autoregressive training schedule all shape the final forecast. Some of these choices may matter much more than the others.

This problem asks for an open global forecaster that matches the three-day skill of the leading learned models, trained within a small compute budget and fully documented so that others can reproduce it.

## Why it matters

Universities and national forecasting services want to adapt global forecasters to their own needs and regions. A reproducible model trained on a modest budget lets them do this without depending on a single company's system.

## The benchmark

Status: **needed**.

The reference is ERA5 reanalysis, used as truth on a held-out test period from 2020 to 2022, with the test years kept back from training by the benchmark keepers. The score is the 500 hPa geopotential RMSE at 3 days, compared with the published GraphCast score on the same test set, using the WeatherBench 2 framework.

The harness reports the RMSE on the test period, the training time on 8 H100 GPUs, and the forecast time for 10 days at 0.25° on one H100 GPU.

## What exists today

GraphCast, Pangu-Weather, FourCastNet and related models show that learned global forecasts can match or beat operational physics-based forecasts at medium range for many variables. Their training uses large data and compute, and the full training recipes are not always easy to reproduce. Smaller open efforts exist, but few match the leading skill at three days with a documented small budget.

## Where to start

Begin with an existing open architecture and the WeatherBench 2 evaluation. Train at lower resolution first, to find the best loss and schedule for a small budget. Check the skill at 3 days on a validation year. Then move to 0.25° and the full test period. Record every training choice and its cost, so that others can reproduce the result.

## What counts

Meeting all three targets is a full solution. A model that matches the skill target but needs ten times the training budget earns partial credit for the skill and forecast-time targets.
