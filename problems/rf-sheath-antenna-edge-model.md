---
id: rf-sheath-antenna-edge-model
title: Model of radio-frequency sheath effects near heating antennas
short: A model of the edge voltages and extra heat that radio-frequency heating antennas create at the plasma edge, which can damage the walls and limit heating power.
field: plasma
tags:
- rf sheath
- antenna
- edge plasma
- heating
- wall
difficulty: 58
benchmark: needed
status: open
reviewed: false
unlocks: Antenna designs and power limits could be set by a model that predicts the edge voltage, not by a safety margin applied to the whole system.
target:
- metric: Rectified sheath voltage vs measured values on held-out public discharges with ICRF heating, relative error
  goal: ≤ 30 %
- metric: Wall heat flux near the antenna vs a reference edge code on held-out geometry, relative error
  goal: ≤ 35 %
- metric: Time per antenna and plasma case, one 64-core CPU node
  goal: ≤ 10 min
compute: Full-wave and edge code runs on a cluster for the reference set. The final model is meant to run on a CPU node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Radio-frequency antennas used for heating create strong electric fields near the plasma edge. These fields drive currents into the nearby walls and produce rectified voltages across thin sheaths. The sheath voltage can push hot ions onto the wall and damage it, and it limits how much heating power an antenna can use.

The edge field depends on the antenna, the plasma density at the edge, and the magnetic field lines that connect the antenna to the wall. The sheath is thin and nonlinear, so the voltage is hard to predict from the wave field alone. Full edge codes can resolve it, but they are slow to set up and run.

The problem asks for a model that predicts the rectified sheath voltage and the wall heat flux near an antenna, checked against measurements on held-out discharges and a reference edge code on held-out geometry.

## Why it matters

Heating and wall teams need the sheath voltage to set antenna power limits and to protect the wall. On day one, a team could check whether a planned antenna setting exceeds the voltage limit, and reduce its power before the shot.

## The benchmark

Status: **needed**.

The reference is measured rectified sheath voltages from public ICRF discharges, and wall heat fluxes from an edge code for a set of antenna geometries. The held-out discharges and geometries are chosen before the model is built, and a further set is generated after the model is frozen. The harness reports the voltage and heat flux errors on the held-out set, and times one case on one 64-core node.

## What exists today

Simple sheath voltage estimates are used in antenna design and power limits, and they are conservative in many cases. Full-wave and edge calculations capture the effect in detail, but they are slow and their results depend on the wall and sheath boundary conditions. Measured voltages exist for several devices and are used to check the simple models.

## Where to start

Start with the simple rectified voltage estimate and compare it with the measured voltages. Then add the edge density and the field line connection to the antenna, and test on held-out discharges. Keep the boundary condition for the sheath fixed while testing, and vary it later. Report the discharges where the estimate is far from the measurement, and whether they share a feature.

## What counts

A model that meets the voltage, heat flux and timing targets on the held-out set meets the problem. Partial credit goes to a model that matches the voltage on one device, or one that gives a conservative bound that is not checked against measurements.
