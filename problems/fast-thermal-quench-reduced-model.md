---
id: fast-thermal-quench-reduced-model
title: Fast reduced model of the thermal quench in a disruption
short: A quick model of the first stage of a fusion plasma disruption, when the stored heat is lost in a few milliseconds.
field: plasma
tags:
- disruption
- thermal quench
- reduced model
- tokamak
- heat loss
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Disruption loads for a design could be estimated in seconds, so the wall and vessel checks run for every candidate scenario.
target:
- metric: Thermal quench duration vs measured values on held-out public discharges, relative error
  goal: ≤ 30 %
- metric: Peak heat flux to the wall during the thermal quench vs reference MHD simulation, held-out case, relative error
  goal: ≤ 35 %
- metric: Time per discharge estimate, one laptop CPU
  goal: ≤ 1 s
compute: A laptop CPU for the model. Reference data is public measured discharges, plus a small set of MHD simulations on a cluster.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A disruption is a sudden loss of confinement in a tokamak. The thermal quench is its first stage, when the plasma loses most of its stored heat in a few milliseconds. The heat lands on the walls in a short, intense pulse, and the speed of the quench decides how much of the wall takes the load.

The thermal quench is driven by the growth of large magnetic islands that stream heat out of the core. The process is fast and three-dimensional, so full simulations are costly, and simple scaling laws give only rough values for the duration.

The problem asks for a reduced model that predicts the duration and the wall load of the thermal quench, checked against measured discharges and a few full simulations.

## Why it matters

Design teams need the wall loads from disruptions to set limits on the vessel and plasma-facing parts. On day one, a team could screen a set of scenarios and see which ones give a dangerous thermal quench.

## The benchmark

Status: **needed**.

The reference is measured thermal quench durations from public discharges, and wall heat fluxes from a set of MHD simulations for a few shapes. The held-out discharges and simulations are chosen before the model is built, and a further set is generated after the model is frozen. The harness reports the duration and peak-load errors and times one estimate on one laptop CPU.

## What exists today

Scaling laws for thermal quench duration are used in planning and roughly match measured durations. Full 3D MHD simulations of the quench exist and are informative, but they are too costly for scans. Reduced models that combine the island physics with a wall load estimate, tested on held-out discharges across devices, are not established.

## Where to start

Start from the standard scaling law for the duration and check its residuals on the public discharges. Add a term for the island growth using the simulation set. Keep a held-out set of discharges from the start. Report the devices and conditions where the model is least accurate, and the size of the error there.

## What counts

A model that meets the duration, peak-load and timing targets on the held-out discharges meets the problem. Partial credit goes to a model that matches the duration on the public set but not the wall load, or one that is accurate on a single device.
