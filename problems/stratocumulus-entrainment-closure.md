---
id: stratocumulus-entrainment-closure
title: How dry air mixes into the top of marine cloud decks
short: A rule for how fast dry air from above is drawn into the top of low cloud decks, which controls how fast the cloud thins out.
field: climate
tags:
- stratocumulus
- entrainment
- cloud top
- marine clouds
- closure
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Climate models could predict the amount of marine cloud, which is one of the largest sources of spread in how much sunlight the planet reflects.
target:
- metric: Entrainment rate and cloud liquid water path in a set of large-eddy simulation cases, on hidden cases (relative error)
  goal: ≤ 20 %
- metric: Cloud fraction after 2 simulated days in a single-column test, against the reference (absolute error)
  goal: ≤ 5 percentage points
- metric: Cost per column compared with the standard closure, one 64-core CPU node
  goal: ≤ 1.2 times the standard cost
compute: A few GPU-weeks for large-eddy simulation references. Column tests take a few CPU-hours.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A flat deck of marine stratocumulus is topped by a thin, sharp inversion. Dry air above the inversion is pulled down into the cloud top as turbulence mixes the layer. This entrainment dries and thins the cloud. Over the oceans, it decides how much of the sunlight is reflected back to space.

Climate models use closures to say how fast this mixing happens. The closures are simple functions of the cloud and the inversion, and they disagree with each other and with detailed simulations. Small changes in the entrainment rate can switch the cloud from a bright deck to a broken or thin one.

This problem asks for an entrainment closure that matches large-eddy simulations of marine cloud across a range of inversions and sea surface temperatures. It should predict the cloud amount in a column model and cost little extra.

## Why it matters

Climate modellers would use it on day one to test how marine cloud responds to warming. The response of these clouds is one of the main reasons climate projections differ in their warming estimates.

## The benchmark

Status: **needed**.

The reference is large-eddy simulations of marine stratocumulus over a range of inversion strengths, subsidence rates and sea surface temperatures. Some cases are generated after the closure is frozen, and the benchmark keepers hold them back. The harness reports the entrainment and liquid water path errors on the hidden cases, the cloud fraction error in a column model and the cost on one 64-core CPU node.

## What exists today

Several closures are in use in climate models. They capture the main trend of entrainment with the inversion strength, but they disagree for thin clouds and for changes in sea surface temperature. Large-eddy simulations capture the process but are too costly for global runs. Cloud amount in these regions remains one of the most uncertain parts of models.

## Where to start

Diagnose the entrainment rate from several large-eddy simulations using the cloud-top budget. Compare existing closures on the same cases and find where each fails. Fit a closure that uses the inversion strength, the cloud top height and a measure of the cloud's liquid water. Test in a column model for two simulated days and check that the cloud does not disappear or saturate.

## What counts

Meets the target if all three lines pass on hidden cases. Partial credit for a closure that passes the entrainment line across cases, or one that predicts the cloud amount well in one sea surface temperature range but not others.
