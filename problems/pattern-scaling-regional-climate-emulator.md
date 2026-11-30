---
id: pattern-scaling-regional-climate-emulator
title: A pattern-scaling emulator of regional climate change
short: A simple, trained emulator that gives regional temperature and precipitation change for any global warming level, matching a large model ensemble.
field: climate
tags:
- pattern scaling
- climate emulator
- regional climate
- ensemble
- precipitation
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Impact studies could get regional climate change for any warming level in seconds, consistent with the full model ensemble.
target:
- metric: Regional mean temperature change at held-out ensemble members and held-out scenario, RMSE vs the full model
  goal: ≤ 0.2 K
- metric: Regional mean precipitation change at held-out members and scenario, RMSE vs the full model
  goal: ≤ 0.2 mm per day
- metric: Time to produce a regional map for one scenario, one 64-core CPU node
  goal: ≤ 1 s
compute: A laptop for development. Training uses the archived ensemble output.
starting_points:
- name: CMIP6
  url: https://pcmdi.llnl.gov/CMIP6/
  note: The archive of multi-model climate projections, a standard source of training data.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Regional climate change is often estimated with pattern scaling. A global warming level is set, and the local change is taken as a fixed pattern multiplied by the global mean temperature. The pattern comes from a model or an ensemble of models. This is a simple, cheap approach, widely used for impact studies.

The method assumes the pattern is steady and linear. For precipitation, it often is not, and the pattern can change with the emission scenario and with the models used. A trained emulator can relax these assumptions, but it must be checked against models it did not see.

This problem asks for a regional emulator that gives temperature and precipitation change for any warming level, is fitted to a multi-model ensemble, and matches the full models on held-out members and scenarios better than a fixed pattern.

## Why it matters

Impact groups for water, agriculture and health need regional change at specific warming levels. An emulator that is consistent with the full ensemble, and that shows its errors, lets them compare many scenarios quickly.

## The benchmark

Status: **needed**.

The reference is the regional change from full climate models in the public archive, for held-out ensemble members and a held-out scenario. The benchmark keepers withhold a set of models from training, and add a further scenario after the code is frozen. The emulator's regional maps are compared with the full models' maps, cell by cell.

The harness reports the regional mean and cell-wise RMSE for temperature and precipitation at held-out members, and the time to produce a regional map on one 64-core CPU node.

## What exists today

Pattern scaling is widely used in impact studies and in climate assessments. Its errors for precipitation are known to be large in some regions. Trained emulators of regional change exist in research, but they are often tested on the same models they were fitted to. Tests on held-out models and scenarios are less common.

## Where to start

Begin with a fixed pattern fitted to all models, and measure its error on a held-out model. Add a state-dependent term for the scenario, and check whether the error drops. Use a regularized regression across models, rather than a deep network, as a first try. Report errors by region, and keep the pattern scaling baseline in every comparison.

## What counts

Meeting all three targets is a full solution. An emulator that beats pattern scaling for temperature, but not for precipitation, earns partial credit for the temperature and speed targets.
