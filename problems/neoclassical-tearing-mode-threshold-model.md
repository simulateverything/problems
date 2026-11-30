---
id: neoclassical-tearing-mode-threshold-model
title: Predictor of the island size threshold from experimental data
short: A model of the size a magnetic island must reach before it locks and stops a fusion plasma, checked against measured discharges.
field: plasma
tags:
- tearing mode
- island
- neoclassical
- disruption
- validation
difficulty: 65
benchmark: needed
status: open
reviewed: false
unlocks: Operators and designers could tell in advance which discharges risk island locking, and how much control action buys.
target:
- metric: Seed island width threshold for a locked mode vs measured discharges, held-out devices, relative error
  goal: ≤ 25 %
- metric: Correct prediction of locking or no locking on held-out discharges, fraction correct
  goal: ≥ 85 %
- metric: Time per discharge prediction, one 64-core CPU node
  goal: ≤ 1 min
compute: A CPU node for the model. Reference data is public measured discharge data from several devices, plus reduced MHD runs to build the physics terms.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A magnetic island forms where a tearing mode has opened the field. Island growth in a rotating plasma is slowed by the plasma's own currents. A small island may stay harmless, but beyond a threshold it can slow the plasma's rotation until it locks to the wall. A locked island can end the discharge quickly.

The threshold depends on the pressure, the rotation and the currents, and it differs between devices. Reduced models include these terms, but their parameters are usually fitted to one machine. The result is a model that works where it was tuned and can fail elsewhere.

The problem asks for a model of the locking threshold that uses shared physics terms and predicts locking on measured discharges from devices it was not fitted to.

## Why it matters

Operators and control teams use the threshold to decide when to apply control coils or cut the heating. On day one, a team could check a planned discharge against the threshold and adjust the plan before the shot.

## The benchmark

Status: **needed**.

The reference is measured island widths and locking events from public discharge data across several devices, with held-out devices chosen and frozen before the model is built. A further set of discharges is generated after the model is frozen. The harness reports the threshold error and the locking classification accuracy on the held-out devices, and times one prediction on one 64-core CPU node.

## What exists today

Reduced threshold models based on island physics are used in control studies and can match measured thresholds on the devices they were fitted to. Their parameters often do not carry over between machines, and their accuracy across devices has not been widely tested on held-out data. Full nonlinear island simulations are too costly to use as a predictor.

## Where to start

Collect the public discharge data and set up a held-out device split from the beginning. Start with the simplest threshold formula and check it on each device. Add the rotation and current terms one at a time, and test whether each one helps on the held-out devices. Report which devices the model fails on, and whether the failures share a cause.

## What counts

A model that meets the threshold, classification and timing targets on held-out devices meets the problem. Partial credit goes to a model that fits the threshold on one device, or one that predicts locking well but gives no threshold value.
