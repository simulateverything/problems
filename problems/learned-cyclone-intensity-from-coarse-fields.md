---
id: learned-cyclone-intensity-from-coarse-fields
title: Predicting tropical cyclone peak winds from coarse atmosphere fields
short: A trained model that estimates how strong a tropical cyclone will become over the next three days, from coarse atmospheric fields.
field: climate
tags:
- tropical cyclones
- intensity
- machine learning
- forecasting
- rapid intensification
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Forecasters and emergency planners could get a fast second opinion on storm strength, with a clear rate of rapid intensification.
target:
- metric: Maximum sustained wind 72-hour ahead forecast vs IBTrACS best track, held-out Atlantic and Pacific seasons, mean absolute error
  goal: ≤ 8 knots
- metric: Rapid intensification (30 knots or more over one day) detected on held-out seasons, hit rate
  goal: ≥ 0.5
- metric: Inference time for 100 storms, one H100 GPU
  goal: ≤ 1 s
compute: Training on several decades of reanalysis and best tracks, a few GPU-days. Inference is trivial.
starting_points:
- name: IBTrACS
  url: https://www.ncei.noaa.gov/products/international-best-track-archive
  note: The best-track record that supplies the storm intensities to predict.
- name: ERA5
  url: https://cds.climate.copernicus.eu
  note: A reanalysis that gives the atmosphere around each storm, to use as input.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Forecasters know where a tropical cyclone is likely to go, but its strength is harder to predict. Intensity depends on the warmth of the ocean under the storm, on wind shear, on dry air, and on small-scale structure in the core. The biggest errors come from rapid intensification, when a storm gains many knots in a day.

Operational intensity forecasts combine statistics with physics-based models. Learned models can use many more inputs, but they are trained on a small number of storms. Their skill is easy to overstate if the test uses the same storms, or the same season, as training.

This problem asks for a trained model that predicts peak intensity three days ahead, beats a simple persistence baseline, and detects rapid intensification on whole seasons it did not see.

## Why it matters

Forecasters, shipping and coastal emergency planners use intensity forecasts to decide on evacuation and closures. A tested learned model that is good at rapid intensification would add a useful opinion, especially in basins with little observation.

## The benchmark

Status: **needed**.

The reference is the observed peak wind in the IBTrACS best track, and the inputs are ERA5 fields at the storm centre. Held-out seasons are assigned by the benchmark keepers, and the model is frozen before testing. Scores include mean absolute error at 72 hours, and rapid intensification hit rate, compared with a persistence baseline in which the storm keeps its current intensity.

The harness reports these scores for each basin, and the time to run inference for 100 storms on one H100 GPU.

## What exists today

Statistical intensity models, of the kind used operationally, combine climatology and persistence with environmental predictors. Learned forecasters have shown skill on the strongest storms and in well-observed basins. They are weaker on rapid intensification, which is rare and sensitive to small-scale structure. Many published tests use too few seasons to show that the gains are reliable.

## Where to start

Use IBTrACS storms as the target, and ERA5 fields around each storm as inputs. Include the storm's own recent history. Hold out whole seasons and whole basins. Compare with persistence and with a statistical intensity model. Test rapid intensification on its own, because average errors can hide it.

## What counts

Meeting all three targets is a full solution. A model that beats persistence on mean error but misses the rapid intensification target earns partial credit.
