---
id: gpu-satellite-radiance-operator
title: A GPU forward operator for satellite radiances
short: A fast calculation that predicts what a weather satellite should see, given the model's atmosphere, so observations can be compared with the model.
field: climate
tags:
- observation operator
- satellite radiances
- radiative transfer
- gpu
- data assimilation
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Forecast centres could assimilate far more satellite channels per cycle, because the forward calculation no longer limits the run.
target:
- metric: Simulated brightness temperature vs a line-by-line reference, RMSE over all test channels and profiles
  goal: ≤ 0.1 K
- metric: Wall time for 10⁶ atmospheric profiles across 100 channels, one H100 GPU
  goal: ≤ 10 s
- metric: Licence
  goal: OSI-approved, builds from source
compute: A few GPU-hours for development. Reference calculations take a CPU cluster for a day.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Weather forecasts start from a model state that is adjusted to fit observations. Many observations are satellite measurements of radiance, the energy an instrument receives in each channel. To compare a satellite reading with the model, a forward operator must first predict what the instrument would see for the model's atmosphere.

That prediction is a radiative transfer calculation. It is accurate, but it is slow for the many channels and profiles in a single assimilation cycle. Forecast centres therefore use only a subset of channels, and that limits the information they can use.

This problem asks for a GPU version of a satellite radiance forward operator that matches a trusted reference within instrument noise, and is fast enough to use every channel in each cycle.

## Why it matters

Assimilation teams want to use more satellite data, since it is a large part of what constrains the atmosphere. A faster operator makes it practical to add channels, and to test new instruments before they go into operations.

## The benchmark

Status: **needed**.

The reference is a line-by-line radiative transfer calculation, run on the same atmospheric profiles and surface properties. The test set is a set of profiles drawn from a public reanalysis, with a held-out part kept back by the benchmark keepers, including cold, dry and cloudy cases. Clear-sky cases are scored separately.

The harness reports the brightness temperature error by channel, and the wall time for 10⁶ profiles across 100 channels on one H100 GPU and on one 64-core CPU node.

## What exists today

Operational radiative transfer codes for satellite radiances are accurate and well tested, and they run on CPUs. Their speed limits how many channels and profiles can be used in each cycle. GPU ports of parts of these calculations exist, but a full, validated GPU operator for many instruments is less common, and the cost of a port is high for each new instrument.

## Where to start

Start with a single instrument and a few channels. Port the gas optics first, since most of the cost sits there. Check each part against the reference, channel by channel. Then extend to all channels and to the cloudy cases. Keep the clear-sky case as a fast test during development.

## What counts

Meeting all three targets is a full solution. An operator that is accurate for clear skies but misses the cloudy cases earns partial credit for the speed and licence targets.
