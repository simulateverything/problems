---
id: submesoscale-restratification-scheme
title: Restratifying the upper ocean from small eddies
short: A scheme for the small, fast eddies in the upper ocean that restore layering after winter mixing, a process coarse models do not see.
field: climate
tags:
- submesoscale
- restratification
- mixed layer
- eddies
- ocean models
difficulty: 74
benchmark: needed
status: open
reviewed: false
unlocks: Ocean models could restore the upper-ocean layering after winter mixing, which sets how much heat and carbon the surface layer holds.
target:
- metric: Rate of restratification of the mixed layer, against submesoscale-resolving simulations on hidden regions (relative error)
  goal: ≤ 25 %
- metric: Mixed layer depth and surface stratification in a coarse global run, against the reference (RMS error)
  goal: ≤ 10 m
- metric: Cost per column compared with the standard eddy scheme, one 64-core CPU node
  goal: ≤ 1.3 times the standard cost
compute: Several GPU-weeks for submesoscale-resolving references. Coarse global tests need a few CPU-weeks.
starting_points:
- name: MOM6
  url: https://github.com/NOAA-GFDL/MOM6
  note: An ocean model with a submesoscale restratification parameterization to compare against.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In winter, the upper ocean loses heat and mixes to a deep layer. In spring, the mixed layer has a lot of potential energy stored in it. Fronts and small eddies, a few kilometres across, release this energy and restore layering. This restratification changes how quickly the surface layer warms and how much carbon it keeps.

Submesoscale eddies are too small for coarse ocean models to resolve. Their parameterizations are simple, and they are tuned to restratify at a single rate. The rate depends on the front strength, the mixed layer depth and the season, so a single rate gives the wrong answer in many places.

This problem asks for a restratification scheme that depends on the local front strength and mixed layer depth. It should match submesoscale-resolving simulations on hidden regions and keep the mixed layer close to the reference in a coarse global run.

## Why it matters

Ocean modellers would use it on day one to get the depth and stratification of the upper ocean right. These set how fast the surface layer warms in spring and how much carbon is drawn down.

## The benchmark

Status: **needed**.

The reference is submesoscale-resolving simulations of regional ocean fronts across several seasons and latitudes, plus a coarse global run with the same forcing. A hidden set of regions is kept back by the benchmark keepers, and the reference runs are generated after the scheme is frozen. The harness reports the restratification rate error on the hidden regions, the mixed layer error in the global run and the cost on one 64-core CPU node.

## What exists today

Several parameterizations for submesoscale restratification exist, and they are used in some ocean models. They work for typical fronts, but they use a single rate or a simple dependence on the front strength. The seasonal and regional dependence is only partly captured. Submesoscale-resolving models are costly and cover limited regions.

## Where to start

Run a small submesoscale-resolving regional model with a front and measure the restratification rate over a few weeks. Compare the rate with the standard parameterization. Fit a rate that depends on the front strength, the mixed layer depth and the surface buoyancy flux. Test on regions held back from fitting, then in a coarse global run with several years of spin-up.

## What counts

Meets the target if all three lines pass on hidden regions and in the global run. Partial credit for a scheme that passes the rate line in one season, or one that matches the mixed layer in the global run but not the regional rates.
