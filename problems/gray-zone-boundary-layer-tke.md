---
id: gray-zone-boundary-layer-tke
title: Boundary layer turbulence that works at every grid size
short: A turbulence scheme that adjusts as the model grid shrinks, so that the mixing is not doubled when the model starts to resolve eddies itself.
field: climate
tags:
- grey zone
- turbulence
- tke
- scale-aware
- boundary layer
difficulty: 58
benchmark: needed
status: open
reviewed: false
unlocks: Models could be run at a range of grid sizes without retuning their boundary layer mixing, which makes resolution tests trustworthy.
target:
- metric: Heat flux and mixed layer depth at grid spacings from 100 m to 2 km, against large-eddy simulation references on hidden cases (relative error)
  goal: ≤ 15 % at each grid spacing
- metric: Change in surface temperature between grid spacings, against the reference change (difference)
  goal: ≤ 0.5 K
- metric: Cost per grid point compared with the standard turbulence scheme, one 64-core CPU node
  goal: ≤ 1.2 times the standard cost
compute: A few GPU-weeks for large-eddy references at several grid sizes. Column and regional tests need a few CPU-weeks.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

At coarse resolution, a model's boundary layer scheme must mix all of the turbulence. At fine resolution, the model starts to resolve the larger eddies itself, and the scheme should do less. In between, both can act at once, so mixing is counted twice or missed. This is the grey zone of turbulence.

Most turbulence schemes were written for one scale, and their output changes with grid size in ways the real atmosphere does not. Modellers therefore retune their schemes for each resolution, which makes resolution tests hard to interpret.

This problem asks for a boundary layer turbulence scheme that scales with the resolved share of turbulence. It should match large-eddy references across grid sizes and keep the change in surface temperature between grid sizes close to the reference change.

## Why it matters

Regional modellers and forecast developers would use it on day one to run the same model at several resolutions. It would make it clearer how much of any change comes from resolution and how much from the scheme.

## The benchmark

Status: **needed**.

The reference is large-eddy simulations of the same boundary layer cases at several grid spacings, plus coarse runs for comparison. The benchmark keepers hold back a hidden set of cases, generated after the scheme is frozen. The harness reports the heat flux and mixed layer errors at each grid spacing, the surface temperature change between spacings and the cost on one 64-core CPU node.

## What exists today

Some modelling centres use scale-aware turbulence schemes that reduce the mixing as the grid shrinks. These help but often leave a gap or a double count in the grey zone. Changes in grid size still shift the results in many models. No scheme yet matches large-eddy references across the full grey zone.

## Where to start

Run one large-eddy case at several coarse grid spacings and measure how much turbulence the resolved flow carries at each. Build a scale-dependent factor that drops as the resolved share rises. Check that the total mixing, resolved and parameterized, stays close to the reference at each spacing. Tune the factor on training cases only.

## What counts

Meets the target if all three lines pass on hidden cases. Partial credit for a scheme that passes the heat flux line at two grid spacings, or one that keeps the surface temperature change close to the reference but not the mixed layer depth.
