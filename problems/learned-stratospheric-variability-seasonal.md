---
id: learned-stratospheric-variability-seasonal
title: Learned stratospheric variability for seasonal winter forecasts
short: A trained model of the high-altitude polar winds that drive sudden winter weather changes, used to improve seasonal forecasts.
field: climate
tags:
- stratosphere
- polar vortex
- seasonal forecasting
- machine learning
- teleconnections
difficulty: 75
benchmark: needed
status: open
reviewed: false
unlocks: Seasonal forecasts for the northern winter could carry a better signal of cold outbreaks weeks ahead, where the stratosphere is the source of the skill.
target:
- metric: Polar vortex wind at 10 hPa, anomaly correlation at a 60-day lead, held-out winters vs the physics-based seasonal forecast
  goal: ≥ the physics-based forecast's correlation
- metric: Surface temperature over Europe in the coldest winter weeks, Brier skill score at a 30-day lead, held-out winters
  goal: ≥ 0.1
- metric: Wall time for one 60-day forecast, one H100 GPU
  goal: ≤ 5 min
compute: Reanalysis and forecast archives for training, a few GPU-days. Inference is fast.
starting_points:
- name: ERA5
  url: https://cds.climate.copernicus.eu
  note: The reanalysis that gives the stratospheric winds and the surface record for training and testing.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The stratospheric polar vortex is a band of strong westerly winds, high above the pole in winter. When it weakens suddenly, cold air can spill south into Europe and North America, weeks later. These events are among the main sources of skill in seasonal forecasts for the northern winter, and they are hard to predict.

Physics-based seasonal forecasts capture some of this, but with limited skill. Learned models can find patterns in the stratosphere that precede these events, but the record of strong events is short, and the risk of learning a pattern that is only a coincidence is high.

This problem asks for a learned model of stratospheric variability that improves the skill of seasonal forecasts for winter surface temperature, tested on winters held out from training.

## Why it matters

Gas, power and public health planners depend on whether a cold spell is coming. A tested signal from the stratosphere, weeks ahead, would support decisions about supply and heating.

## The benchmark

Status: **needed**.

The reference is ERA5 reanalysis for the stratospheric winds and the surface temperature, and archived physics-based seasonal forecasts for the same winters. The benchmark keepers hold out a set of winters, which are not used in training, and the most recent winters are added after the code is frozen. Scores use the held-out winters only.

The harness reports the correlation of polar vortex winds at a 60-day lead, the Brier skill score for cold weeks at 30 days, and the wall time for one forecast on one H100 GPU.

## What exists today

Physics-based seasonal forecasts capture some stratospheric variability, and their skill for winter surface temperature is modest. Statistical and learned models of the stratospheric precursors exist, and some have shown skill on a few winters. Because strong events are rare, these results are sensitive to the choice of winters, and few have been tested on a long set of held-out winters.

## Where to start

Begin with a regression on a few stratospheric indices, such as the polar vortex wind, and test it on held-out winters. Add a learned model of the vertical structure of the anomaly, and check whether it gains skill. Test on a long set of winters, not a few. Keep the physics-based forecast as the baseline, and combine the two if it helps.

## What counts

Meeting all three targets is a full solution. A model that matches the physics-based correlation but does not improve surface temperature skill earns partial credit for the first and third targets.
