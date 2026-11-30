---
id: learned-hourly-precipitation-emulator-daily-variability
title: A learned precipitation emulator with realistic daily variability
short: A trained emulator that gives daily rainfall for a region under any scenario, with the day-to-day variability of a full model.
field: climate
tags:
- precipitation
- climate emulator
- daily variability
- stochastic
- impacts
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Hydrology and crop studies could run long daily rainfall series for many scenarios, with realistic wet and dry spells.
target:
- metric: Frequency of dry spells of ten days or more at held-out members, error vs the full model
  goal: ≤ 15%
- metric: Daily precipitation distribution at held-out members, Kolmogorov–Smirnov distance from the full model
  goal: ≤ 0.05
- metric: Time to generate 100 years of daily rainfall for one region, one 64-core CPU node
  goal: ≤ 1 min
compute: A few CPU-hours for training on archived daily output. The emulator runs in seconds per region.
starting_points:
- name: CMIP6
  url: https://pcmdi.llnl.gov/CMIP6/
  note: The archive of climate model output that supplies daily training data.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Impact studies need daily rainfall, not only the average. Crops, rivers and soils respond to wet and dry spells, and to the sequence of days, not to the monthly total. Full climate models give daily rainfall, but only for a few runs, and at coarse grid cells.

A learned emulator can produce long daily series for a region, conditioned on a warming level. Its challenge is the sequence. Daily rain is intermittent and clustered, and an emulator that gets the average right can still miss the dry spells that matter most.

This problem asks for a learned daily rainfall emulator that reproduces the daily distribution, the dry and wet spells and the change with warming, checked on held-out model members.

## Why it matters

Farm planners, water managers and hydrologists use daily rainfall series in models of crops, reservoirs and floods. An emulator that generates many years quickly, with the right persistence, would let them test long-run risks.

## The benchmark

Status: **needed**.

The reference is daily precipitation from full climate models in the public archive, for held-out members and held-out warming levels. The benchmark keepers withhold a set of members from training, and add a further warming level after the code is frozen. Spell statistics and daily distributions are compared with the full models' output for the same region.

The harness reports the error in dry spell frequency, the distribution distance at held-out members, and the time to generate 100 years of daily rainfall for one region on one 64-core CPU node.

## What exists today

Weather generators and stochastic rainfall models are used in hydrology and agriculture. They are fitted to observations or to single models, and they are usually conditioned on a few statistics. Learned emulators of daily rainfall conditioned on warming exist in research. Tests on held-out models and warming levels, with the dry spell statistics that matter for impacts, are less common.

## Where to start

Begin with a classic weather generator fitted to one full model, and measure the dry spell error on a held-out model. Add a warming-level term to its parameters. Then try a learned model of the wet-day probability and the amounts. Check the spell statistics, not only the mean. Keep the classic generator as the baseline.

## What counts

Meeting all three targets is a full solution. An emulator that matches the daily distribution but misses the dry spell frequency earns partial credit for the distribution and speed targets.
