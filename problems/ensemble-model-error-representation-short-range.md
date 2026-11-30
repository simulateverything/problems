---
id: ensemble-model-error-representation-short-range
title: Representing model error in a short-range forecast ensemble
short: A method that adds realistic random model errors to a forecast ensemble, so its spread matches how wrong the forecast turns out to be.
field: climate
tags:
- ensemble forecasting
- model error
- stochastic physics
- spread
- short-range forecast
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Short-range ensembles could give honest probabilities for rapid changes, such as the onset of heavy rain.
target:
- metric: Spread-to-error ratio of 2 m temperature and 10 m wind, held-out forecasts, short lead times up to two days, one H100 GPU
  goal: ≥ 0.9 and ≤ 1.1
- metric: Continuous ranked probability score vs the unperturbed-model ensemble, held-out forecasts
  goal: ≥ 5% lower
- metric: Extra cost of the stochastic scheme per forecast step, one H100 GPU
  goal: ≤ 10% extra
compute: Ensemble forecasts for several seasons, a few GPU-days each. Development is a few GPU-weeks.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A forecast ensemble is meant to show its own uncertainty. Each member starts from a slightly different state. However, the members all run the same imperfect model, so the errors that come from the model itself are not captured. The ensemble is then too narrow, especially for short-range forecasts of small-scale events.

Model error can be represented by random perturbations added during the run. Stochastic physics schemes do this, by perturbing the parts of the physics that are most uncertain, such as convection and boundary layer mixing. They must add the right amount of spread in the right places, without harming the mean forecast.

This problem asks for a stochastic model-error scheme that brings the ensemble spread into line with the actual error on held-out forecasts, and improves the probability forecasts without worsening the mean.

## Why it matters

Short-range ensembles drive warnings for storms, fog, and wind gusts. A spread that is too small gives false confidence, and one that is too large makes warnings less useful. A well-tested scheme helps forecasters trust the probabilities they are given.

## The benchmark

Status: **needed**.

The reference is a set of ensemble forecasts over several seasons, verified against surface observations from public station networks. Held-out seasons and lead times are kept back by the benchmark keepers, and a season is generated after the code is frozen. The scheme is compared with an unperturbed-model ensemble on the same cases.

The harness reports the spread-to-error ratio for temperature and wind, the continuous ranked probability score relative to the baseline, and the extra cost per forecast step on one H100 GPU.

## What exists today

Stochastic physics schemes are used in several operational ensembles. They reduce under-dispersion at many lead times. The tuning is usually done by hand for each model and season, and the gains are often reported for a few variables. Testing across seasons, lead times and the variables users care about, with held-out verification, is less common in open work.

## Where to start

Start with the simplest scheme, a random perturbation of one physics tendency. Check the spread-to-error ratio by lead time on a single season. Add a second scheme for the boundary layer, and check the gain in the score. Then test on held-out seasons. Keep the unperturbed ensemble as the baseline at every step.

## What counts

Meeting all three targets is a full solution. A scheme that fixes the spread but makes the mean forecast worse earns partial credit for the spread and cost targets.
