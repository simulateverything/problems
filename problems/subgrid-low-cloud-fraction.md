---
id: subgrid-low-cloud-fraction
title: How much of a grid box is covered by low cloud
short: A way to estimate the fraction of each model grid box that is cloudy, from the humidity variation inside the box.
field: climate
tags:
- cloud fraction
- subgrid variability
- low clouds
- parameterization
- humidity
difficulty: 38
benchmark: needed
status: open
reviewed: false
unlocks: Models could show a more realistic cloud cover in each grid box, which changes the sunlight they absorb and reflect.
target:
- metric: Low cloud fraction against satellite-derived and large-eddy reference fractions on hidden regions (absolute error)
  goal: ≤ 5 percentage points
- metric: Cloud liquid water in the cloudy part of the grid box, against the reference (relative error)
  goal: ≤ 15 %
- metric: Cost per column, one 64-core CPU node, against the standard cloud fraction scheme
  goal: ≤ 1.1 times the standard cost
compute: A few GPU-weeks for large-eddy references and a satellite data pipeline. Tests take a few CPU-hours.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A model grid box is often 50 to 100 kilometres across, while clouds are much smaller. A box can be partly cloudy even when its average humidity is below saturation. The cloud fraction is the share of the box that is cloudy. It sets how much sunlight the cloud reflects and how much it traps.

Most models assign a cloud fraction from the average humidity, using a rule that switches on when the box reaches a threshold. The rule ignores how uneven the humidity is inside the box. It can miss thin clouds and overstate thick ones, and the error changes the reflected sunlight.

This problem asks for a cloud fraction scheme that uses the spread of humidity in the box, as well as its average. It should match satellite and large-eddy estimates of low cloud in hidden regions and cost little more than the standard rule.

## Why it matters

Climate modellers would use it on day one to get the low cloud amount and its response to warming. Satellite and cloud scientists would use it to compare models with observed cloud cover.

## The benchmark

Status: **needed**.

The reference is satellite-derived low cloud fractions for several regions and large-eddy simulations of humidity fields within grid boxes. Regions are split by ocean basin: some are used for fitting, and a hidden set of regions is kept back by the benchmark keepers. The harness reports the cloud fraction error, the liquid water error and the cost on one 64-core CPU node.

## What exists today

Most climate models use a cloud fraction rule based on the mean humidity and a threshold, sometimes with a simple spread term. These rules capture the main patterns of cloud cover but miss thin clouds and their response to warming. Satellite products help constrain the result, but they have their own uncertainties.

## Where to start

Collect large-eddy humidity fields and compute the cloud fraction for several averaging sizes. Fit a rule that uses the mean humidity and its spread, with a few parameters. Check that the cloud fraction stays between zero and one, and that it grows smoothly with humidity. Test in a column model against satellite cloud amounts for a region held back from fitting.

## What counts

Meets the target if all three lines pass on hidden regions. Partial credit for a rule that passes the cloud fraction line on one ocean basin, or one that gets the cloud fraction right but not the liquid water.
