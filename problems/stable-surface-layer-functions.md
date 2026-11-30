---
id: stable-surface-layer-functions
title: Surface-layer mixing rules for very still nights
short: Better formulas for how wind and temperature change near the ground on very still nights, when the usual rules break down.
field: climate
tags:
- surface layer
- monin-obukhov
- stable boundary layer
- stability functions
- observations
difficulty: 26
benchmark: needed
status: open
reviewed: false
unlocks: Models could predict night-time frost and surface cooling more accurately, which matters for crops and for minimum temperature forecasts.
target:
- metric: Surface wind and temperature gradient in very stable conditions, against tower observations on hidden nights (RMS error)
  goal: ≤ 15 % of the observed range
- metric: Surface heat flux in the most stable cases, against eddy-covariance measurements on hidden nights (relative error)
  goal: ≤ 25 %
- metric: Cost per call, one 64-core CPU node, against the standard formula
  goal: ≤ 1.1 times the standard cost
compute: Small. Fitting uses data already collected, and tests run on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Near the ground, the wind and temperature change with height in a way that depends on how stable the air is. The standard rules, called Monin-Obukhov similarity, work well for typical days. On very still nights they break down, because the turbulence becomes weak and patchy.

Models use functions of stability to link the surface fluxes to the profiles of wind and temperature. The functions are fitted to observations, mostly from days with moderate stability. Their behaviour in very stable air is poorly constrained, and models often cool the surface too much or too little on clear nights.

This problem asks for stability functions that work across the full range of observed conditions, including very stable nights. They should match tower and flux measurements on hidden nights and cost about the same as the standard functions.

## Why it matters

Forecasters use surface temperature on clear nights to predict frost. Agricultural and climate scientists use the same surface cooling to study frost risk and the night-time heat balance.

## The benchmark

Status: **needed**.

The reference is tower and eddy-covariance measurements from several sites, with wind, temperature and flux data at multiple heights. Sites and nights are split by site: part is used for fitting and part is a hidden set of sites, kept back by the benchmark keepers. The harness reports the profile errors and the flux error on the hidden set, and the cost on one 64-core CPU node.

## What exists today

The standard stability functions date from the 1970s and were fitted to moderate conditions. They fit most observations but do poorly in very stable air, and several newer functions have been proposed. Models still disagree on the surface temperature on clear nights, and the errors are largest where observations are sparse.

## Where to start

Collect flux and profile data from several sites and sort them by stability. Measure the error of the standard functions in the most stable bins. Fit a new function with a few parameters that flattens or changes slope at high stability, and test it on a site held back. Check that the function is continuous and does not blow up at any stability.

## What counts

Meets the target if all three lines pass on hidden sites. Partial credit for a function that passes the profile line at one site type, or one that fits the fluxes well but not the wind profile.
