---
id: sparse-sensor-plasma-state-estimator
title: Sparse-sensor state estimator for tokamak plasmas
short: A method that estimates the full state of a tokamak plasma from a few sensors, running quickly enough to track it during a discharge.
field: plasma
tags:
- state estimation
- sparse sensors
- kalman filter
- tokamak
- real-time
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Machines with few diagnostics could still run feedback on a full plasma state, which opens up control on smaller devices.
target:
- metric: Estimated temperature and density profiles vs full offline reconstructions, held-out discharges
  goal: Within 10% RMS
- metric: Estimate error when one sensor is removed, vs the full-sensor estimate
  goal: ≤ 2× the full-sensor error
- metric: Update time per sensor frame, one laptop CPU core
  goal: ≤ 1 ms
compute: Building the reduced basis and the filter uses past discharges and a modest amount of offline computation. The running filter is small.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A tokamak has many places where the plasma state could be measured, but only a few sensors are installed at any one position. Control needs the profiles of temperature and density everywhere, not just at the sensors. Filling that gap is a state estimation problem.

Kalman-type filters do this well for linear systems. Plasma profiles are not linear, and a filter that ignores this can drift. A full nonlinear estimator is accurate but too slow for a live loop.

This problem asks for a state estimator that takes a few sensor readings and returns the full profiles within a millisecond per frame. It must match offline reconstructions on held-out discharges, and it must degrade gracefully when a sensor is lost.

## Why it matters

Control and diagnostic teams need the profiles between sensors to act on the plasma. On day one, a team would replay a set of past discharges through the estimator and compare its profiles with the offline ones, sensor by sensor.

## The benchmark

Status: **needed**.

Reference data are offline profile reconstructions for a public set of discharges with full diagnostic sets. A held-out set is chosen with a fixed rule after the estimator is frozen, and each estimate is compared with the offline profiles. The test includes discharges where one sensor is removed.

The harness reports profile error, sensor-loss error and update time on one laptop CPU core.

## What exists today

Profile estimation with Kalman-type and model-based filters is used in some tokamak control systems. Such filters are often linear and tuned to one device. Honest status: linearized filters work in the range they were built for, but a nonlinear estimator with a validated sensor-loss behaviour across devices is not standard.

## Where to start

Collect the profiles and sensor readings for a set of past discharges. Build a reduced basis from the profiles with a singular value decomposition, and fit a measurement model that maps the basis to the sensors. Run a linear or extended Kalman filter, then test a nonlinear correction on held-out discharges. Remove sensors one by one and record the error.

## What counts

An estimator that meets the profile and sensor-loss targets on held-out discharges, and updates within a millisecond on one core, meets the goal. Partial credit goes to an estimator that meets the profile target with all sensors but not with sensors removed.
