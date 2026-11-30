---
id: convective-momentum-transport-scheme
title: How convection pushes on the winds
short: A scheme for how rising and sinking air in storms moves the wind, a force that climate models often miss or get wrong.
field: climate
tags:
- convective momentum transport
- winds
- cumulus
- parameterization
- climate models
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Models could place the jet streams and tropical winds more correctly, since convection shapes them.
target:
- metric: Zonal wind profile in a global run, against a storm-resolving or observed reference on hidden regions (RMS error)
  goal: ≤ 1 m/s
- metric: Momentum flux from convective updrafts and downdrafts, against large-eddy simulation reference profiles (relative error)
  goal: ≤ 25 %
- metric: Cost compared with the standard scheme, one 64-core CPU node
  goal: ≤ 1.2 times the standard cost
compute: A few GPU-weeks for large-eddy simulation references. Global tests need a few CPU-weeks.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When air rises in a storm, it carries wind speed with it. When air sinks in a downdraft, it brings winds down from above. Over time these sideways transfers of momentum change the winds at many heights, especially in the tropics. This is called convective momentum transport.

Climate models often leave out this effect or use a crude version. Without it, the tropical winds and the jet streams can be too weak or in the wrong place. The error persists even when the heating is right, so it is a separate problem.

This problem asks for a convective momentum transport scheme that works with an existing cumulus scheme. It should match detailed simulations of the momentum flux, keep the global wind profile close to observed values and cost only a little more.

## Why it matters

Climate modellers would use it on day one to improve tropical winds and the placement of the jet stream. Weather forecasters would use it to improve wind forecasts near storms.

## The benchmark

Status: **needed**.

The reference is large-eddy simulations of convective momentum fluxes across a range of wind shears, plus observed zonal wind profiles from reanalysis data. The benchmark keepers hold back a hidden set of regions and seasons, generated after the scheme is frozen. The harness reports the momentum flux error, the wind profile error and the cost on one 64-core CPU node.

## What exists today

Some climate models include a convective momentum transport scheme based on a simple mass-flux form. These help the winds but depend on assumed updraft and downdraft properties. Detailed simulations capture the effect, but the cost is too high for global runs. The effect is often tuned to fix other biases, which hides its real error.

## Where to start

Compute the momentum flux from large-eddy simulations under several wind shears and check it against a simple mass-flux form. Fit a correction in terms of the shear and the updraft mass flux. Test the scheme in a single-column model against the reference first, then in a global model over one season. Watch for compensating errors in other parts of the model.

## What counts

Meets the target if all three lines pass on hidden regions and seasons. Partial credit for a scheme that passes the momentum flux line in a single column, or one that improves the winds in one region but not in the tropics as a whole.
