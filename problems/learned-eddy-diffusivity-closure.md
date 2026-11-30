---
id: learned-eddy-diffusivity-closure
title: A learned mixing rule for the daytime boundary layer
short: A trained rule that says how strongly turbulence mixes heat and moisture near the ground, fitted to detailed simulations of the daytime boundary layer.
field: climate
tags:
- boundary layer
- eddy diffusivity
- turbulence closure
- machine learning
- large-eddy simulation
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Models could mix heat and moisture near the ground as detailed simulations do, which sets the surface temperatures and the start of clouds.
target:
- metric: Heat and moisture profiles in the mixed layer, against large-eddy simulation reference profiles on hidden days (RMS error)
  goal: ≤ 0.3 K and ≤ 0.2 g/kg
- metric: Height of the mixed layer top at midday, against the reference (relative error)
  goal: ≤ 10 %
- metric: Cost per column compared with the standard eddy diffusivity scheme, one 64-core CPU node
  goal: ≤ 1.3 times the standard cost
compute: A few GPU-days to fit to large-eddy simulation data. Column tests need a few CPU-hours.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

On a sunny day, the ground warms the air above it. Warm bubbles rise and mix the lowest kilometre or two of the atmosphere into a well-mixed layer. How fast this mixing happens sets the temperature near the ground and the height at which clouds form.

Climate models describe this mixing with an eddy diffusivity, a number that says how strongly the turbulence spreads heat and moisture. Standard formulas use simple functions of the wind and stability. They are tuned to match a few cases, and they often mix too little or too much in the middle of the layer.

This problem asks for a learned closure that predicts the eddy diffusivity from local profiles, trained on detailed simulations. It should match those simulations on hidden days and run in a model at a cost close to the standard scheme.

## Why it matters

Weather forecasters and climate modellers would use it on day one to get midday temperatures and the depth of the mixed layer right. Errors here show up as wrong surface heat and cloud base height in their forecasts.

## The benchmark

Status: **needed**.

The reference is large-eddy simulations of the daytime boundary layer over a range of surface heating, wind and moisture. The benchmark keepers hold back a hidden set of days, generated after the closure is frozen. The harness reports the profile errors and the mixed layer depth error on the hidden days, and the cost on one 64-core CPU node.

## What exists today

Eddy diffusivity schemes are used in most weather and climate models. They are simple and stable, but they are known to mix too weakly in the upper part of the mixed layer in some cases. Machine-learned closures have been tested on large-eddy data, usually offline, and few have been run in column models for long periods.

## Where to start

Compute the eddy diffusivity from a set of large-eddy simulation days, using the flux-gradient definition. Fit a small model in terms of the local wind shear, buoyancy and height above the surface. Enforce that the diffusivity is non-negative and goes to zero at the top of the layer. Test in a single-column model early, since offline skill does not guarantee online skill.

## What counts

Meets the target if all three lines pass on hidden days. Partial credit for a closure that passes the profile line offline, or one that runs stably in a column model but misses the mixed layer depth line.
