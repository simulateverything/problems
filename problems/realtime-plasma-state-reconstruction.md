---
id: realtime-plasma-state-reconstruction
title: Real-time plasma state reconstruction from magnetic sensors
short: A fast method that rebuilds the plasma shape and key profiles from sensor readings during a discharge, in time for a controller to use them.
field: plasma
tags:
- real-time
- state reconstruction
- tokamak
- magnetic sensors
- control
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Controllers could act on an accurate picture of the plasma within the same discharge, instead of on a delayed one.
target:
- metric: Plasma boundary position error vs full offline reconstruction, held-out discharges
  goal: ≤ 1 cm, 95th percentile
- metric: Latency from sensor frame to reconstructed state, one laptop CPU core
  goal: ≤ 1 ms
- metric: Runs the shared sensor-frame format on all benchmark discharges, pass/fail
  goal: All discharges run
compute: Training uses offline reconstructions of past discharges, which is a modest cost. Inference must fit in a millisecond, so the model is kept small.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A tokamak controller needs to know the plasma shape and position while the discharge runs. The sensors that measure the magnetic field around the plasma give indirect readings. A full reconstruction solves for the shape from them, but a full solve is too slow for a control loop that runs every millisecond.

Fast reconstructions exist, but they can be off when the plasma moves quickly or takes an unusual shape. A controller that acts on a wrong picture can make the discharge worse.

This problem asks for a reconstruction method that gives the plasma boundary and key profiles from magnetic sensor readings within a millisecond. It must match a full offline reconstruction on held-out discharges, including fast transients.

## Why it matters

Control teams need a live picture of the plasma to hold its position and shape. On day one, a team would run the method on replayed past discharges and check that the boundary it reports matches the offline result during the fast moves.

## The benchmark

Status: **needed**.

Reference data are offline equilibrium reconstructions from public discharge records, with the sensor readings for each frame. A held-out set of discharges is chosen with a fixed rule after the method is frozen, and each frame is compared with the offline result. The set includes fast transients and rapid position changes.

The harness reports boundary error and frame latency on one laptop CPU core.

## What exists today

Real-time equilibrium reconstruction codes run on many tokamaks, and they are used in control. They are usually tuned to one device and need careful setup. Honest status: operational codes work, but a general method that is fast, accurate and reproducible across devices is not yet shared.

## Where to start

Take an open equilibrium code and generate offline reconstructions for a set of past discharges. Train a compact model that maps sensor frames to the boundary and profiles, using these as targets. Check the latency on a single core, then test on held-out discharges with fast transients. Compare with a simple least-squares baseline to show where the model adds value.

## What counts

A method that meets the boundary and latency targets on held-out discharges, and runs all benchmark discharges, meets the goal. Partial credit goes to a method that meets the latency target only on the discharges it was trained on.
