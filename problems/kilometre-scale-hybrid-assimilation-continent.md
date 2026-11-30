---
id: kilometre-scale-hybrid-assimilation-continent
title: Kilometre-scale hybrid assimilation over a continent
short: A data assimilation system for a convection-permitting regional model, combining an ensemble with a variational analysis at 1 km.
field: climate
tags:
- hybrid assimilation
- kilometre scale
- regional model
- radar
- convection
difficulty: 72
benchmark: needed
status: open
reviewed: false
unlocks: Nowcasting and flood forecasts could start from an analysis that resolves individual storms, updated every hour.
target:
- metric: Analysis error at held-out surface stations and radar rainfall, RMSE for temperature, wind and rain rate, 1 km regional model
  goal: ≤ 1.05× the operational analysis error
- metric: Forecast skill of 1-hour rainfall vs held-out radar, fraction skill score
  goal: ≥ 0.5
- metric: Wall time for one hourly analysis over a continent of 2000 × 2000 grid points, one H100 GPU
  goal: ≤ 10 min
compute: A few GPU-weeks of development. Each analysis cycle takes minutes on a GPU node.
starting_points:
- name: DART
  url: https://github.com/NCAR/DART
  note: An open ensemble assimilation system, a base for the ensemble part of the hybrid.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

At 1 km, a model can resolve individual thunderstorms and their outflow. The observations that matter most for these storms, such as radar reflectivity and dense surface stations, are fine in space and time. A good initial state needs to fit these data, and the errors in the state can have large, sharp structure.

Hybrid methods combine a flow-dependent error estimate from an ensemble with a variational fit to observations. At this scale, the ensemble is small, and localization and the handling of radar data are hard. The observations are also not always linear functions of the state.

This problem asks for a hybrid assimilation system at 1 km over a continent, with radar and surface data, that produces analyses and short forecasts close to an operational system, and runs on GPUs fast enough for hourly updates.

## Why it matters

Nowcasting, flood and wind forecasts for a region depend on the initial state at small scales. A regional hybrid system that updates each hour would let warnings respond to the storms that are actually in the radar.

## The benchmark

Status: **needed**.

The reference is the analysis from an operational regional system, run on the same observations. Radar and station observations for a held-out period are withheld by the benchmark keepers, and a further period is generated after the code is frozen. Analyses are scored against held-out stations and radar, and forecasts are compared with radar rainfall.

The harness reports analysis RMSE, one-hour rainfall skill, and the wall time per hourly analysis for a 2000 by 2000 grid on one H100 GPU.

## What exists today

Operational regional centres run hybrid systems at kilometre scale, with variational analysis and ensembles. Their codes are tuned for specific models and radar networks, and most are not open. Research systems at 1 km exist, but few are tested on held-out periods across a whole continent, or run at hourly cycling on GPUs.

## Where to start

Begin with a small domain at 4 km, using a few months of radar and station data. Check the hybrid weights and localization on held-out periods. Move to 1 km and a larger domain. Use radar data through a simple forward operator first, then test a more physical one. Measure the cycle time on the reference GPU at each step.

## What counts

Meeting all three targets is a full solution. An analysis that matches the operational error but misses the runtime target earns partial credit for the error targets.
