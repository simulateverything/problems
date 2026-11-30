---
id: permafrost-carbon-thaw-model
title: A permafrost carbon model that resolves thaw at landscape scale
short: A model that tracks how thawing permafrost releases carbon at scales of a kilometre, fast enough for century-long runs.
field: climate
tags:
- permafrost
- soil thaw
- carbon release
- land model
- high resolution
difficulty: 74
benchmark: needed
status: open
reviewed: false
unlocks: Estimates of how much carbon permafrost will release this century, with local detail, instead of broad ranges.
target:
- metric: Active layer thickness at held-out borehole sites, RMSE
  goal: ≤ 0.2 m
- metric: Soil carbon loss at held-out incubation or eddy-covariance records
  goal: within the observed uncertainty
- metric: Wall time for 100 simulated years on a 1 km grid over one Arctic region, one H100 GPU
  goal: ≤ 24 h
compute: Many thousands of grid-cell years per run, and GPU-days for calibration. Development needs a dedicated team.
starting_points:
- name: CTSM
  url: https://github.com/ESCOMP/CTSM
  note: A land model with soil thermal and carbon physics, a base to build on.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Permafrost holds a large store of soil carbon, much of it frozen for thousands of years. As the ground warms, the top layer thaws each summer, and microbes can turn the thawed carbon into carbon dioxide and methane. How much is released depends on how deep the thaw goes, how wet the ground is, and what kind of soil it is.

The key processes happen at scales of tens of metres, while large models use cells tens of kilometres wide. Within one cell, snow, peat and drainage vary a lot, and that variation sets where the thaw happens. Local models resolve this, but they do not scale to whole regions.

This problem asks for a permafrost carbon model that carries local thaw into large domains at kilometre scale, and is checked against field measurements it was not tuned on.

## Why it matters

Projections of carbon feedback from the Arctic need an estimate that has local detail and a clear error range. A model at this scale could support regional land management and tell policy groups where thaw matters most.

## The benchmark

Status: **needed**.

Measured borehole records from public databases, covering active layer thickness and carbon incubation or eddy-covariance data, are split into training and held-out groups. Held-out records come from sites and years not used in tuning. Some sites are held out by the benchmark keepers and added after the code is frozen.

The harness reports active layer thickness error at held-out boreholes, soil carbon loss against held-out observations, and wall time for 100 simulated years on a 1 km grid over one Arctic region on one H100 GPU.

## What exists today

Large Earth system models include permafrost and soil carbon, but at coarse resolution, where thaw depends on subgrid variation that the model does not resolve. Local, high-resolution models exist, and remote sensing products describe thaw at regional scales. Few models carry local thaw physics into large domains at a cost that allows many runs.

## Where to start

Start with a single site model that matches boreholes well. Build a subgrid representation of snow and drainage that can be run over many cells cheaply. Test it on a small region with a 1 km grid. Calibrate on a training set of sites and hold out the rest. Measure cost as wall time per cell year on the reference hardware.

## What counts

Meeting all three targets is a full solution. A model that resolves thaw well at a few sites but cannot reach the regional runtime earns partial credit for the thaw targets.
