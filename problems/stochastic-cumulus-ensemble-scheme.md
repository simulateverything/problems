---
id: stochastic-cumulus-ensemble-scheme
title: A cumulus scheme that samples many storms, not one average
short: A convection scheme that draws a random set of cloud types for each grid box, so that the spread of storms is represented as it is in nature.
field: climate
tags:
- stochastic parameterization
- cumulus
- ensemble
- uncertainty
- convection
difficulty: 62
benchmark: needed
status: open
reviewed: false
unlocks: Models could show the natural spread of storm behaviour in a grid box, and so the uncertainty that a single average hides.
target:
- metric: Ratio of the spread of convective heating across ensemble members to the spread in storm-resolving reference runs
  goal: ≥ 0.8 and ≤ 1.2
- metric: Mean precipitation and heating profiles, against the storm-resolving reference on hidden cases (relative error)
  goal: ≤ 15 %
- metric: Cost per ensemble member, one 64-core CPU node
  goal: ≤ 2 times the deterministic scheme
compute: Tens of GPU-days to build storm-resolving references. Each ensemble test needs a few CPU-hours.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A grid box in a climate model covers many square kilometres. Inside it, the convection could be a single storm, a cluster of cumulus, or nothing at all. Today's schemes give one average answer for the box. In nature, the same large-scale conditions can produce quite different storms.

A stochastic scheme draws a random set of convective states, each with its own mass flux and heating, from a distribution set by the large-scale state. Over many draws, the average should match the observed average. The spread should also match the spread seen in detailed simulations. The method has been studied in theory, but few schemes are ready for climate use.

This problem asks for a stochastic cumulus scheme that keeps the mean right, gives the right spread, and costs about twice the deterministic version per member.

## Why it matters

Climate modellers and forecast centres would use it on day one to add realistic spread to ensemble runs. It would help in judging how much of a forecast's uncertainty comes from small-scale convection.

## The benchmark

Status: **needed**.

The reference is storm-resolving simulations over a set of large-scale states, run to produce the typical spread of convective heating in a grid box. The benchmark keepers hold back a hidden set of large-scale states, generated after the scheme is frozen. The harness reports the spread ratio, the mean-profile error and the cost of one ensemble member on one 64-core CPU node.

## What exists today

Stochastic convection schemes are in use or under test at several modelling centres, and some work in ensemble forecasts. They often add noise in a simple way that does not match the spread of storm-resolving runs. Deterministic schemes remain the default in climate models. Matching both the mean and the spread is the open issue.

## Where to start

Compute the spread of heating in storm-resolving runs for a few large-scale states. Start with a simple distribution of cloud mass flux, tied to the large-scale humidity and buoyancy. Check the mean first, then tune the spread against the reference. Make sure each draw keeps the water and energy budgets closed.

## What counts

Meets the target if all three lines pass on hidden cases. Partial credit for a scheme that passes the mean line alone, or one that gets the spread right for some large-scale states but not all.
