---
id: stellar-magnetic-cycle-surrogate
title: Surrogate model of stellar magnetic activity cycles
short: A fast stand-in for full dynamo simulations that predicts how a star's magnetic activity cycle will change.
field: astrophysics
tags:
- activity-cycles
- dynamo
- surrogate-model
- time-series
- stellar-activity
difficulty: 33
benchmark: needed
status: open
reviewed: false
unlocks: Activity cycles could be predicted for many stars at once, for planning observations and for studies of how activity changes with age.
target:
- metric: Cycle period vs the full dynamo model it copies, held-out parameter sets
  goal: ≤ 5% error
- metric: Activity amplitude vs the full model, held-out parameter sets, relative error
  goal: ≤ 15%
- metric: Time to produce a 100-year activity series, one laptop CPU
  goal: ≤ 1 s
compute: Generating training series needs a few months of GPU time for full dynamo runs. Training and prediction run on a laptop or a single GPU.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Stars with convective envelopes and rotation have magnetic cycles, and the length and amplitude of these cycles change with age and rotation. Global dynamo simulations reproduce them but are too slow to run for many stars or for long times. A surrogate model learns from a set of these simulations, so that the cycle can be predicted for new parameters in a fraction of a second. The difficulty is that the cycles of a dynamo are sensitive to small changes, so the surrogate must be checked on parameters it has not seen, and it must say when its predicted cycle is unreliable. The task is to build and test such a surrogate.

## Why it matters

Activity cycles drive the variability seen in stellar brightness, and they affect planet detection and space weather. A surrogate that predicts cycles for many stars lets observers plan programmes and let modellers test how activity changes with age.

## The benchmark

Status: **needed**.

The reference values are cycle periods and amplitudes from the full dynamo simulations, computed with the same stellar parameters. Training series come from full global dynamo simulations at a set of rotation rates and convective parameters. Held-out parameter sets, drawn after the surrogate is frozen, include values outside the training range. The harness reports the cycle period and amplitude errors against the full simulations, and the time for a 100-year series on one laptop CPU.

## What exists today

Global dynamo simulations give cycles that reproduce some features of stellar activity. Simple reduced models of the dynamo give cycle periods that follow the observed trends but do not match individual simulations closely. Surrogates for dynamo output have been explored for specific parameter sets, and their accuracy outside those sets is not known.

## Where to start

Begin with a reduced dynamo model and fit its cycle period to a small set of full simulations at one rotation rate. Use the fit to predict the cycle for held-out rotation rates. Then add the amplitude, and extend the training set to more rotation rates. Report the uncertainty in each prediction.

## What counts

Meeting the target means predicting cycle periods within 5% and amplitudes within 15% for held-out parameter sets, with a 100-year series in one second on a laptop CPU. Partial credit goes to a surrogate that predicts the period alone.
