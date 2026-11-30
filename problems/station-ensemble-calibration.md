---
id: station-ensemble-calibration
title: Calibrated probability forecasts for thousands of stations
short: A fast way to correct ensemble weather forecasts at each station, so the stated probabilities match what happens.
field: climate
tags:
- ensemble forecasting
- post-processing
- calibration
- probabilistic forecast
- surface weather
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Every station forecast could come with probabilities that are reliable, refreshed each cycle without manual tuning.
target:
- metric: Continuous ranked probability score at held-out stations, 2 m temperature and 10 m wind, vs the raw ensemble
  goal: ≥ 5% lower
- metric: Share of held-out observations inside the 90% prediction interval
  goal: ≥ 85% and ≤ 95%
- metric: Time to fit all stations for one season, one 64-core CPU node
  goal: ≤ 10 min
compute: A laptop for development. Fitting for thousands of stations takes minutes on one CPU node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A weather ensemble runs the forecast model many times, each with slightly different starting conditions. The spread of the members is meant to show how uncertain the forecast is. Raw ensembles are often biased, and their spread is often too narrow or too wide, especially at single stations where local terrain matters.

Post-processing fixes this. The raw ensemble is adjusted at each station using its past errors, so the forecast probabilities match the outcomes. Simple methods fit a normal distribution with adjusted mean and spread. More flexible methods can capture other shapes, but they need more data to fit.

This problem asks for a fast, reliable post-processing method that calibrates station forecasts for many stations at once, and beats the raw ensemble on held-out stations and seasons.

## Why it matters

Energy traders, road authorities and farmers act on the chance of frost, wind or heavy rain at their site. A calibrated probability at each station gives them a number they can use, and it shows when the forecast is too confident.

## The benchmark

Status: **needed**.

The reference is the observed 2 m temperature and 10 m wind at a few thousand public surface stations, from past seasons. Stations and seasons are split so that the test set is never used to fit. A held-out season is kept back by the benchmark keepers and added after the code is frozen. The test compares the probabilistic forecasts against the observations.

The harness reports the continuous ranked probability score relative to the raw ensemble, the coverage of the 90% interval, and the time to fit all stations for one season on one 64-core CPU node.

## What exists today

Ensemble model output statistics, quantile regression and related methods are widely used at forecast centres and in research. They are reliable when fitted for each station with enough data. Fitting for many stations, adapting across seasons, and keeping the results reliable at stations with short records, is less well covered by open tools.

## Where to start

Fit a simple normal-distribution correction first, using the ensemble mean and spread for each station and season. Pool stations with similar terrain to stabilize short records. Compare against the raw ensemble and the climatology. Then try a flexible shape, and check whether it helps on held-out seasons. Report coverage at each lead time.

## What counts

Meeting all three targets is a full solution. A correction that improves the score but misses the coverage target earns partial credit for the score and runtime targets.
