---
id: extreme-hourly-rain-scaling-gauges
title: Hourly extreme rainfall scaling from sparse gauge records
short: A statistical model that describes how the heaviest hourly rain rises with temperature, using station data that is patchy in space and time.
field: climate
tags:
- extreme rainfall
- gauges
- scaling
- statistics
- floods
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Flood planners could get heavy-rain estimates for any location, with the warming signal and its uncertainty.
target:
- metric: Hourly 1-in-20-year rainfall at held-out gauges, relative error vs the gauge record
  goal: ≤ 20%
- metric: Change in hourly extreme rain per degree of warming at held-out gauges, sign and magnitude
  goal: within the gauge's 95% confidence interval
- metric: Wall time for a continental map, one 64-core CPU node
  goal: ≤ 10 min
compute: Measured gauge records from many stations, plus a temperature reanalysis. A few CPU-hours per fit.
starting_points:
- name: ERA5
  url: https://cds.climate.copernicus.eu
  note: A reanalysis that supplies the temperature covariate for each station.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Heavy rain is one of the clearest consequences of a warmer climate. Warmer air holds more moisture, and the heaviest hourly rain tends to rise faster than the daily average. A common guide is that extremes rise about 7% per degree of warming, close to the Clausius–Clapeyron rate. Observed hourly scaling varies a lot by region and by storm type, though.

Hourly rain gauges are the best direct record, but the records are short and patchy, with gaps and changes in instruments. A station on its own gives a noisy estimate of a rare event. Pooling stations helps, but can hide local differences.

This problem asks for a statistical model that pools gauges sensibly, gives heavy-rain return levels and their change with temperature, and is tested on stations held out of the fit.

## Why it matters

Flood planners, drainage engineers and insurers need estimates of hourly heavy rain at specific places. A pooled model that says how these estimates depend on temperature would help them plan for a warmer climate.

## The benchmark

Status: **needed**.

The reference is measured hourly rainfall from national gauge networks, held out by station and by year. A few hundred stations are held out by the benchmark keepers, and the years chosen for testing are kept back as well. The fit is frozen before testing. Compare the return levels and temperature scaling at held-out stations.

The harness reports the relative error in 1-in-20-year rainfall at held-out gauges, whether the scaling is inside each gauge's confidence interval, and the wall time for a continental map on one 64-core CPU node.

## What exists today

The Clausius–Clapeyron scaling is widely used as a guide for heavy rain. Observed hourly scaling varies with region and storm type, and some regions show much larger or smaller values. Hourly records are short and patchy. Pooled models that keep local behaviour can be fitted, but methods that test their own uncertainty on held-out stations are less common.

## Where to start

Fit a generalized extreme value model with a temperature covariate, pooling stations by region. Hold out whole stations, not only years, in testing. Compare with a station-by-station fit. Use a bootstrap for uncertainty. Check that the fitted scaling is physically reasonable in each region.

## What counts

Meeting all three targets is a full solution. A model that fits the return levels but misses the temperature scaling at held-out gauges earns partial credit for the first and third targets.
