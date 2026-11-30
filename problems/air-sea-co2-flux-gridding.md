---
id: air-sea-co2-flux-gridding
title: Gridding ocean CO₂ measurements into a monthly flux map
short: A method that fills the gaps in ship and float measurements of ocean CO₂ to give a monthly map of air-sea exchange, with error bars.
field: climate
tags:
- air-sea co2
- ocean carbon
- gridding
- observations
- machine learning
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Monthly maps of ocean carbon uptake that carbon budgets and models can be checked against, with honest uncertainty.
target:
- metric: Surface pCO₂ at held-out cruises and float years, RMSE against the observations
  goal: ≤ 8 µatm
- metric: Share of held-out observations inside the 90% interval of the method's ensemble
  goal: ≥ 85% and ≤ 95%
- metric: Wall time for a 1° global monthly field, 1982 to 2020, one 64-core CPU node
  goal: ≤ 1 hour
compute: Training on several decades of observations, a few GPU-days. The deliverable is the code, plus the map it produces.
starting_points:
- name: SOCAT
  url: https://socat.info
  note: The community database of surface ocean CO₂ measurements from ships and other platforms.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Ships and autonomous floats measure the CO₂ in surface seawater and in the air above it. Their tracks are uneven in space and time. Large parts of the ocean, especially the Southern Ocean and the ice edge, are rarely sampled. To estimate how much carbon the ocean takes up each month, these gaps must be filled.

Simple averages miss the seasonal cycle and the way CO₂ follows temperature and biology. Flexible statistical models can fit the data well, but they can also fit noise, and random splits of the data flatter them. The uncertainty of the result matters as much as the map itself.

This problem asks for a gridding method that fills the gaps, respects the seasons, is tested on whole cruises or float years held out, and gives a calibrated uncertainty.

## Why it matters

Carbon budget assessments and ocean model evaluation use these maps as their reference. A transparent and reusable method lets groups rerun the map with new data, test their own models against it, and see how much the answer depends on the method.

## The benchmark

Status: **needed**.

Observations come from the public SOCAT database, filtered by its quality flags. Held-out data are whole cruises or whole float years, not random points, so the test checks the method's ability to predict new regions and seasons. A held-out set of recent observations is kept by the benchmark keepers and added after the code is frozen.

The harness reports the RMSE of the map at held-out points, the coverage of the ensemble intervals, and the runtime on one 64-core CPU node.

## What exists today

Several research groups publish gridded surface CO₂ products made from this kind of data, using neural networks, mapping techniques and related statistics. They differ in gap filling and in their uncertainty estimates. The spread between products is widely reported to be largest in poorly sampled regions such as the Southern Ocean. Few of these methods are packaged as open, reusable code that others can rerun with new data.

## Where to start

Use SOCAT with its quality flags. Include predictors that matter physically, such as sea surface temperature, satellite chlorophyll, mixed layer depth and wind speed. Build the seasonal cycle into the model, not as a later correction. Hold out whole cruises or float years in testing. Produce an ensemble for uncertainty, and check its coverage on held-out data. Compare against a simple seasonal climatology as a baseline.

## What counts

Meeting the error, coverage and runtime targets is a full solution. A map that beats the seasonal climatology on held-out data, but misses the coverage target, earns partial credit.
