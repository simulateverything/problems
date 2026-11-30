---
id: pseudo-warming-tropical-cyclone-downscaling
title: Downscaling tropical cyclones under warming on a GPU
short: A fast way to run storm-resolving simulations of tropical cyclones in a warmer climate, starting from storms that were observed.
field: climate
tags:
- tropical cyclones
- downscaling
- pseudo global warming
- gpu
- climate change
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could ask how a storm like one that hit last year would have behaved in a warmer climate, and get an answer in hours.
target:
- metric: Peak wind and rainfall in the warmer run vs a full reference run with the same warming, held-out storms, relative error
  goal: ≤ 15%
- metric: Change in peak rainfall per degree of warming vs the reference, sign and magnitude
  goal: within the reference ensemble spread
- metric: Wall time for one 3 km storm simulation, one H100 GPU
  goal: ≤ 2 h
compute: Storm-resolving regional runs on GPUs, a few GPU-hours per storm. Calibration needs a set of reference runs.
starting_points:
- name: WRF
  url: https://github.com/wrf-model/WRF
  note: A widely used regional weather model, the base for pseudo-global-warming runs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Pseudo-global-warming is a simple way to ask what a past storm would look like in a warmer world. The observed storm is simulated again with the air, sea and humidity shifted by the change that a global model projects. The storm is then a sample of a real event, in a warmer setting.

The method is cheap to set up, but its answer depends on what is shifted and how, and the shift is not the whole climate change. Running a regional model at a few kilometres for many storms is also expensive, and on CPUs each storm takes many hours.

This problem asks for a fast, GPU-based way to run these storm simulations, checked against full reference runs for held-out storms, with a clear account of which changes it captures.

## Why it matters

Researchers use these runs to see how a damaging storm would change with warming. Results inform flood maps and infrastructure guidance. A faster approach would let a group run many storms, and test the sensitivity of each result to its assumptions.

## The benchmark

Status: **needed**.

The reference is a set of full storm-resolving simulations of held-out storms under the same warming, run from a frozen reference model. The benchmark keepers generate these and keep them back until the method is set. Observed storms are used for the present-day case, as a check.

The harness compares peak wind, peak rainfall and track with the reference, and reports the change per degree of warming against the reference ensemble spread, and wall time for one 3 km simulation on one H100 GPU.

## What exists today

Pseudo-global-warming runs are widely used. They add a climate change signal from a global model to observed conditions, then run a regional model. Their results depend on assumptions about how the signal acts at small scales. Running a regional model at 3 km for many storms is costly on CPUs. GPU ports of regional models exist for some codes, but few have been checked against held-out storms.

## Where to start

Start with a WRF case for one storm at 3 km. Add the warming signal as a difference between global model runs. Check whether the downscaled rainfall responds in the expected direction. Compare against a full reference run for held-out storms. Once accuracy is set, port the most costly parts of the regional model to GPU.

## What counts

Meeting all three targets is a full solution. A method that matches the reference storms but misses the wall-time target earns partial credit for the first two.
