---
id: eccd-tearing-mode-stabilization-predictor
title: Predictor of tearing mode stabilization by microwave current drive
short: A model of how aiming microwave heating at a magnetic island can shut the island down, so that the plasma keeps its confinement.
field: plasma
tags:
- tearing mode
- eccd
- stabilization
- island
- control
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Control of island instabilities could be planned in advance, with the beam aim and power set for each discharge.
target:
- metric: Island width after stabilization vs a reference nonlinear MHD calculation with current drive, held-out cases, relative error
  goal: ≤ 25 %
- metric: Required microwave power for stabilization vs measured values on held-out public discharges, relative error
  goal: ≤ 30 %
- metric: Time per scenario, one 64-core CPU node
  goal: ≤ 1 min
compute: Nonlinear MHD runs with current drive on a cluster for the reference set. The model is meant to run per scenario on a CPU node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A magnetic island can grow and lock, and an island is often the first step toward a disruption. Microwave beams can drive current right at the island, and that current can make the island shrink, if the beam is aimed at the right place and at the right time. Operators use this to prevent islands from growing.

The result depends on how well the beam is aimed at the island center, on the island width, and on how the current spreads in the plasma. Nonlinear MHD codes can model the effect, but each run is slow. Simple models give a rough power threshold, and they can miss the effect of aiming errors.

The problem asks for a predictor of the island width after stabilization and of the power needed, checked against a reference nonlinear calculation and measured discharges on held-out cases.

## Why it matters

Control teams use the beam to stop islands before they grow. On day one, a team could plan the beam aim and power for a discharge, and see how much aiming error the plan can tolerate.

## The benchmark

Status: **needed**.

The reference is nonlinear MHD island calculations with current drive for benchmark cases, and measured stabilization powers from public discharges. The held-out cases are chosen before the model is built, and a further set is generated after the model is frozen. The harness compares the island widths and the power thresholds on that set, and times one scenario on one 64-core node.

## What exists today

Simple island and current drive models set the power for stabilization in control studies, and they match the measured power on several devices. Nonlinear MHD codes give the island evolution with current drive, but are slow. The effect of aiming errors and of the island rotation on the threshold is less well mapped.

## Where to start

Start with the simple island width model and the current drive power, and check the threshold against measured values. Add the aiming error as a term, and test it on held-out cases. Then check the island width against the nonlinear reference for a few cases. Report the aiming errors and island widths where the model is least accurate, and what the operating margin looks like.

## What counts

A predictor that meets the island, power and timing targets on the held-out cases meets the problem. Partial credit goes to a predictor that matches the power threshold on one device, or one that predicts the island width without the aiming error.
