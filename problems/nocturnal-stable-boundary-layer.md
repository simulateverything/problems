---
id: nocturnal-stable-boundary-layer
title: Mixing in the very stable night-time boundary layer
short: A scheme for the thin, weakly turbulent layer near the ground on clear, still nights, where turbulence comes and goes in bursts.
field: climate
tags:
- stable boundary layer
- night-time
- intermittent turbulence
- surface cooling
- parameterization
difficulty: 74
benchmark: needed
status: open
reviewed: false
unlocks: Models could predict night-time cooling, frost and the depth of the cold layer near the ground, which are poorly forecast today.
target:
- metric: Surface air temperature and cold layer depth after a clear night, against tower and large-eddy references on hidden nights (RMS error)
  goal: ≤ 1 K and ≤ 20 % in depth
- metric: Surface heat flux during the night, against eddy-covariance measurements on hidden nights (relative error)
  goal: ≤ 30 %
- metric: Cost per column compared with the standard scheme, one 64-core CPU node
  goal: ≤ 1.5 times the standard cost
compute: A few GPU-weeks for large-eddy references. Tower data is already collected. Column tests need a few CPU-days.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

On clear, calm nights the ground loses heat quickly and the air just above it cools. A thin, stable layer forms. Turbulence in this layer is weak and comes and goes in bursts. Between bursts, the air can decouple from the ground, and the surface can cool very fast.

Models handle this layer poorly. Most schemes give a steady mixing that is too strong or too weak, and they often predict surface temperatures that are too warm or too cold on clear nights. The bursts are small and fast, so they are hard to resolve and hard to describe.

This problem asks for a scheme for the stable night-time boundary layer that represents intermittent turbulence and the decoupling from the ground. It should match references on hidden nights, and run in a column model for a whole night at a moderate cost.

## Why it matters

Forecasters would use it on day one to predict the minimum temperature and frost risk. Agricultural scientists and climate researchers would use it to study the night-time heat balance and its change with warming.

## The benchmark

Status: **needed**.

The reference is large-eddy simulations and tower observations of clear, still nights with a range of surface cooling and wind speed. Nights are split by site: some are used for fitting and a hidden set of nights is kept back by the benchmark keepers. The harness reports the temperature and depth errors, the heat flux error on the hidden nights and the cost on one 64-core CPU node.

## What exists today

Standard schemes for the stable boundary layer use stability functions with a cap on mixing. They are stable and fast, but they often miss the decoupling and the strong surface cooling of clear nights. Some models add ad hoc fixes. Intermittent mixing is recognised as a key process, and no scheme yet captures it well across sites.

## Where to start

Study the night-time cases in large-eddy simulations and identify when the surface decouples from the air above. Measure the error of a standard scheme in these cases. Add a term that reduces mixing as the layer becomes more stable, and test a simple intermittency model against the reference. Check that the scheme does not produce unphysical negative heat fluxes.

## What counts

Meets the target if all three lines pass on hidden nights. Partial credit for a scheme that passes the temperature line at one site type, or one that gets the heat flux but not the cold layer depth.
