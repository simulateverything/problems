---
id: tropical-cyclone-risk-under-warming
title: Tropical cyclone risk under warming from few simulated storms
short: A method that estimates how the odds of the strongest tropical cyclones change with warming, using a small set of simulations and records.
field: climate
tags:
- tropical cyclones
- extreme value
- climate change
- return period
- limited data
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Coastal planners could see how the odds of the strongest storms shift with warming, with a test of how much to trust the answer.
target:
- metric: Return period of storms above a 1-in-100-year intensity threshold, vs a held-out high-resolution ensemble, relative error
  goal: ≤ 25%
- metric: Change in storm frequency per degree of warming, vs the held-out ensemble, sign and magnitude
  goal: within the held-out ensemble spread
- metric: Wall time for one basin's estimate, one 64-core CPU node
  goal: ≤ 1 hour
compute: A library of storm-resolving simulations takes hundreds of GPU-hours to build. The estimator itself is cheap.
starting_points:
- name: IBTrACS
  url: https://www.ncei.noaa.gov/products/international-best-track-archive
  note: The observed record, which is short and holds few intense storms.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The strongest tropical cyclones are rare. Observed records cover a few decades, and they contain only a handful of the most intense storms in each basin. Models can make more storms, but they disagree about how many there will be and how strong they will get, as the climate warms.

To estimate the odds of rare storms under warming, researchers combine short records with model output and extreme value statistics. These methods can be sensitive to assumptions, and a result can look precise when it is not. Few methods are tested on cases where the true answer is known.

This problem asks for an estimator that gives return periods and their change with warming from a limited sample, and is tested against a held-out ensemble with a known answer.

## Why it matters

Coastal planning, insurance and infrastructure design rely on the odds of rare storms. An estimator that states how much it can be trusted, given a limited sample, would make these decisions more careful.

## The benchmark

Status: **needed**.

The reference is a held-out set of high-resolution simulations, with different initial conditions and warming levels from those used by the estimator. The benchmark keepers generate it from a frozen model, and withhold it until the method is set. The estimator sees only a subset of the runs, to mimic the short records available in practice.

The harness compares return periods and the change per degree of warming with the held-out ensemble, and reports the bias the estimator gets from a short sample.

## What exists today

Estimates of tropical cyclone change under warming rely on observed records, which are short and rich in weak storms, and on models, which disagree about frequency and intensity. Statistical downscaling and storm resampling methods make use of limited data, but their results depend strongly on assumptions. Tests that recover a known answer are rarely done.

## Where to start

Build the estimator on a small subset of the high-resolution runs. Use extreme value statistics on storm intensity, and a storm generator for the tails. Test on the held-out runs with different warming levels. Use a sampling design that matches the data available in practice. Report the bias that comes from short records, not only the central estimate.

## What counts

Meeting all three targets is a full solution. An estimator that gets the present-day return periods but misses the change per degree earns partial credit for the first and third targets.
