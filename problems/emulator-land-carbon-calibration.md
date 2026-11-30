---
id: emulator-land-carbon-calibration
title: Calibrating a land carbon model with an emulator
short: Find the model settings that best match flux tower measurements of land carbon uptake, using a fast stand-in for the model.
field: climate
tags:
- land carbon
- calibration
- emulator
- parameter estimation
- flux towers
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Land carbon projections could rest on settings checked against thousands of flux towers, not on a few hand-tuned runs.
target:
- metric: Monthly gross primary production and net ecosystem exchange at held-out flux tower sites, RMSE vs the default parameter set
  goal: ≥ 20% lower RMSE
- metric: Emulator error vs the full model on 100 fresh parameter sets, relative RMSE
  goal: ≤ 2%
- metric: Calibration wall time for the full parameter set, one 64-core CPU node
  goal: ≤ 1 day
compute: Hundreds of single-site model runs to train the emulator, then a few hundred CPU-hours for the calibration.
starting_points:
- name: FLUXNET
  url: https://fluxnet.org
  note: Shared eddy-covariance measurements of carbon and water exchange from flux towers around the world.
- name: CTSM
  url: https://github.com/ESCOMP/CTSM
  note: A land model with many parameters that can be tuned this way.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A land model has many parameters. They control photosynthesis, respiration, plant growth and water use. Their default values come from a mix of field studies and hand tuning. Flux towers measure how much carbon dioxide and water vapour move between the land and the air at one site. Together, they give a detailed test of the model.

Calibration means finding the parameter values that best match these measurements. A single run of the model at one site is slow to repeat thousands of times. Parameters also interact, so the best choice at one site can be poor at another.

This problem asks for a calibration method that uses a fast emulator of the model, checks the result on sites it never saw, and reports how uncertain the best settings are.

## Why it matters

Modellers who project land carbon uptake need parameter values that hold across climates and vegetation types. A calibrated model with honest error bars can be used to test how land carbon responds to warming, and where the model cannot yet match what towers see.

## The benchmark

Status: **needed**.

Sites are split into training and held-out groups. Calibration uses only the training sites. Each held-out site has its measured monthly carbon and water fluxes, drawn from public flux tower records. The emulator is also tested on fresh parameter sets that were not used in training, against full model runs.

The harness reports the RMSE on held-out sites for the calibrated and default settings, the emulator error on fresh parameter sets, and the wall time on one 64-core CPU node.

## What exists today

Land models are usually tuned by hand, or by small automatic sweeps at a few sites. Emulator-based calibration is well established in other fields, such as hydrology and climate sensitivity studies. Applying it to many flux sites at once, with proper held-out testing, is less common. Site behaviour varies a lot, and the parameters interact, so a good fit at training sites often does not carry over.

## Where to start

Use a screening design to pick the handful of parameters that matter most. Train a Gaussian process or a small neural emulator on full model runs. Use a sequential design that adds new runs where the emulator is least certain. Calibrate on the training sites and check on the rest. Report the spread of good parameter sets, not only one best fit.

## What counts

Meeting all three targets is a full solution. A calibration that fits the training sites but misses on held-out sites earns credit only for the emulator and runtime targets.
