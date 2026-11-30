---
id: scale-aware-convection-blend
title: A convection scheme that works at every grid size
short: A way to blend a convection scheme and resolved storms as the model grid shrinks from tens of kilometres to a few, so that storms are neither counted twice nor missed.
field: climate
tags:
- grey zone
- scale-aware
- convection
- resolution
- parameterization
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Models could change grid size without retuning their convection, which would make resolution studies much more reliable.
target:
- metric: Rainfall and heating profiles at grid spacings from 25 km to 3 km, against storm-resolving reference runs on hidden cases (relative error)
  goal: ≤ 15 % at every grid spacing
- metric: Rain change between a coarse run and a fine run of the same model, against the reference change (difference)
  goal: ≤ 10 % of the reference change
- metric: Cost per model grid point compared with the standard scheme, one 64-core CPU node
  goal: ≤ 1.3 times the standard cost
compute: Tens of GPU-days for storm-resolving references across grid spacings. Testing needs a few CPU-weeks.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A climate model with a grid of 100 km boxes cannot see storms, so it uses a convection scheme for all of them. A model with 1 km boxes sees most storms directly, and it needs no scheme for them. Between the two lies the grey zone, where a grid of 5 to 20 km sees some storms but not others.

In the grey zone, a scheme can count storms twice, once in the resolved flow and once in the parameterization, or can miss them. Most schemes were written for one scale and have a fixed amount of convection. Changing the grid spacing then changes the rain in ways that are not physical.

This problem asks for a scale-aware convection scheme that shifts smoothly from parameterized to resolved storms as the grid shrinks. It should match storm-resolving references across grid sizes and keep the rain change between resolutions close to the reference change.

## Why it matters

Model developers would use it on day one to run the same model at several resolutions without retuning. Regional and climate modellers would use it to plan resolution choices.

## The benchmark

Status: **needed**.

The reference is storm-resolving runs of the same cases at several grid spacings, plus runs at the coarse spacings for comparison. The benchmark keepers hold back a hidden set of cases, generated after the scheme is frozen. The harness reports the rainfall and heating errors at each grid spacing, the change in rain between resolutions and the cost on one 64-core CPU node.

## What exists today

Several modelling centres have scale-aware schemes that reduce the convection as the grid shrinks. These work in some settings but often leave double counting or gaps in the grey zone. The change in rain with resolution is often too large in standard models. No scheme is yet accepted as matching storm-resolving runs across the whole grey zone.

## Where to start

Run one storm-resolving case at several coarse grid spacings and measure how much convection the resolved flow produces at each. Add a scale-dependent factor to the scheme's mass flux that drops as the resolved share rises. Check that the total of resolved and parameterized rain does not change much with grid spacing. Tune the factor on training cases only.

## What counts

Meets the target if all three lines pass on hidden cases. Partial credit for a scheme that passes the rainfall line at two grid spacings, or one that keeps the rain change between resolutions close to the reference but not the profiles.
