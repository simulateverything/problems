---
id: halo-current-vessel-force-predictor
title: Quick predictor of halo current forces on the vessel
short: A fast model that estimates the sideways push on a fusion vessel from the currents that flow through it during a disruption.
field: plasma
tags:
- halo current
- vessel forces
- disruption
- reduced model
- tokamak
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Vessel support checks could run as part of every plasma scenario, not only for the worst-case design.
target:
- metric: Peak sideways force on the vessel vs measured values on held-out public discharges, relative error
  goal: ≤ 25 %
- metric: Halo current peaking factor vs measured values, held-out devices, absolute error
  goal: ≤ 0.2
- metric: Time per scenario, one laptop CPU
  goal: ≤ 1 s
compute: A laptop CPU for the model. Reference data is measured halo currents and forces from public discharges on several devices.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

During a disruption, part of the plasma current flows through the vessel instead of the plasma. Where this halo current crosses the strong magnetic field, it pushes the vessel sideways. The push is largest at the peak of the halo current, and it is set by the current size and how it is spread around the torus.

Measured halo currents vary a lot between discharges. Simple rules give a rough bound on the force, but they are built from a few machines and say little about the spread. Full simulations are needed to predict the peak, and they are too slow for scans.

The problem asks for a quick predictor of the peak sideways force and the peaking factor, checked against measured halo currents on held-out devices.

## Why it matters

Vessel designers use the peak force to set support and bolt limits. On day one, a team could check a planned scenario's expected force and decide whether it needs to be redesigned.

## The benchmark

Status: **needed**.

The reference is measured peak forces and peaking factors from public disruption data across several devices. The held-out devices are chosen before the model is built, and the model is then tested on them. The harness reports the force and peaking factor errors on those devices and times one scenario on one laptop CPU.

## What exists today

Empirical rules for the halo current and the force are in use in vessel design. They are conservative in many cases and fitted to a small set of machines. Full 3D simulations exist for a few cases. Fast predictors that hold up across devices on held-out data have not been widely established.

## Where to start

Start with the empirical bound on the force and compare it with the measured values on each device. Then fit the peaking factor using the plasma current and the wall resistance, and test on held-out devices. Keep the spread in the data in view, and report the probability of a force exceeding the simple bound. Be clear about what the predictor cannot cover.

## What counts

A predictor that meets the force, peaking factor and timing targets on the held-out devices meets the problem. Partial credit goes to a predictor that matches the force on one device, or one that gives the bound but not a peak estimate.
