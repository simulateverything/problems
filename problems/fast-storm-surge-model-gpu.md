---
id: fast-storm-surge-model-gpu
title: A GPU storm surge model that runs in minutes for an active storm
short: A fast model of the sea level rise that a tropical cyclone drives onto a coast, quick enough to update forecasts as the storm moves.
field: climate
tags:
- storm surge
- coastal flooding
- gpu
- shallow water
- tropical cyclones
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Emergency managers could see a surge forecast that updates within minutes as a storm changes course.
target:
- metric: Peak water level at held-out tide gauges, RMSE vs observed levels
  goal: ≤ 0.3 m
- metric: Share of held-out tide gauges where peak surge is within 20% of the observed peak
  goal: ≥ 80%
- metric: Wall time for a two-day surge simulation on a coastal grid of 10⁷ nodes, one H100 GPU
  goal: ≤ 10 min
compute: Bathymetry and tide gauge data, a few GPU-days to set up. Each storm run takes minutes.
starting_points:
- name: ADCIRC
  url: https://adcirc.org
  note: A widely used coastal surge and tide model, and the reference for accuracy.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A storm surge is the rise of sea level that a tropical cyclone pushes onto a coast. Wind piles water against the shore, and low pressure lifts the sea surface. The surge depends on the storm's track and speed, on the shape of the coast, and on the tide at the time. Most of the damage in a flood comes from this rise, not from the wind.

Detailed surge models solve the shallow water equations on a fine grid along the coast. They are accurate, but a run for a large storm can take hours on a cluster. Forecasters need answers as the storm moves, which is hard with current tools.

This problem asks for a GPU surge model that is fast enough to update during a storm, that is accurate at tide gauges, and that is tested on storms held out of its setup.

## Why it matters

Emergency managers decide on evacuations based on surge forecasts. A fast model that updates as the forecast changes would let them act on the latest track, rather than an older run.

## The benchmark

Status: **needed**.

The reference is tide gauge observations of water level during past storms, together with output from a detailed surge model on the same grid. Storms are held out by the benchmark keepers, and their track and wind forcing is given. The model is run on each held-out storm and compared at the gauges.

The harness reports peak surge error and time series error at held-out gauges, and wall time for a two-day run on one H100 GPU.

## What exists today

Operational surge models run on CPU clusters and are accurate, but a full run for a large storm can take a long time. They are usually set up for one coast. GPU shallow-water solvers exist for flooding and for surge. A validated surge model that is fast enough to update during a storm, across several coasts, and that is tested on held-out storms, is less common.

## Where to start

Use a shallow-water solver on a grid that is fine along the coast and coarse offshore. Force it with a wind and pressure field fitted to the storm track. Calibrate bottom friction on training storms. Test on held-out storms and gauges. Measure the trade-off between wall time and accuracy, and keep the detailed reference model as the check.

## What counts

Meeting all three targets is a full solution. A model that matches peak levels but misses the wall-time target earns partial credit for the accuracy targets.
