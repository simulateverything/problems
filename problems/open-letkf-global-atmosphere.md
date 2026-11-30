---
id: open-letkf-global-atmosphere
title: An open ensemble Kalman filter for a global atmosphere model
short: An open, well-tested ensemble data assimilation system that merges observations into a global weather model state every few hours.
field: climate
tags:
- ensemble kalman filter
- letkf
- data assimilation
- global model
- localization
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Research groups could run full data assimilation cycles on their own models, and test new observations, without an operational centre's system.
target:
- metric: Analysis error at held-out radiosonde observations, RMSE for temperature and wind, 25 km global model
  goal: ≤ 1.05× the error of the reference system's analysis
- metric: Ensemble spread vs analysis error, spread-to-error ratio over one month
  goal: ≥ 0.9 and ≤ 1.1
- metric: Wall time per 6-hour analysis cycle, 40 members, one 64-core CPU node
  goal: ≤ 10 min
compute: A few CPU-hours per simulated month for testing. A full season of cycles needs a cluster for a day.
starting_points:
- name: DART
  url: https://github.com/NCAR/DART
  note: An open ensemble data assimilation system, the natural base for an LETKF implementation.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Data assimilation merges observations into a model's state, so each forecast starts from the best estimate of the atmosphere. An ensemble Kalman filter does this by running many model copies, and using their spread to estimate uncertainty. The local version, the LETKF, updates the state separately at each grid point, using only nearby observations.

The filter needs several choices to work well. Localization limits how far an observation can affect the state. Inflation keeps the ensemble from collapsing into too small a spread. Both choices are tuned, and mistakes in either lead to a poor analysis or an overconfident forecast.

This problem asks for an open LETKF system for a global atmosphere model, with localization and inflation that work across seasons, and an analysis error close to a trusted reference system.

## Why it matters

Research groups and national services that cannot run an operational system need a tested filter to study observation impact, model error and new instruments. An open LETKF gives them a common base to compare methods.

## The benchmark

Status: **needed**.

The reference is the analysis from an established assimilation system, run on the same observations and model. Held-out radiosonde observations are withheld from assimilation by the benchmark keepers, and a held-out month is generated after the code is frozen. Analysis errors are scored against these observations, and the spread is compared with the error.

The harness reports analysis RMSE for temperature and wind, the spread-to-error ratio over one month, and the wall time per cycle on one 64-core CPU node.

## What exists today

DART and several operational and research systems implement the ensemble Kalman filter. Operational centres use hybrid systems that mix ensemble and variational methods, and they are tuned for their own models. An open LETKF that is validated against an operational analysis, for a global model at 25 km, and that is documented well enough for others to rerun, is less common.

## Where to start

Begin with a small model and a perfect-model test. Check localization and inflation settings on a few weeks. Add real observations in stages, and check the innovation statistics at each step. Then run a full month and compare with the reference analysis at held-out radiosondes. Keep the configuration in version control, so each result can be reproduced.

## What counts

Meeting all three targets is a full solution. A filter that matches the reference analysis but misses the spread target earns partial credit for the error and runtime targets.
