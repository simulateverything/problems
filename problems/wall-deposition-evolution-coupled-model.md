---
id: wall-deposition-evolution-coupled-model
title: Coupled model of wall erosion and layer growth over pulses
short: A model that follows how the plasma-facing wall changes shape and composition pulse by pulse, as material erodes and redeposits.
field: plasma
tags:
- wall evolution
- mixed material layers
- erosion
- deposition
- tokamak
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Wall lifetime and fuel retention could be forecast over a full campaign, with the wall state updated as the machine runs.
target:
- metric: Layer thickness and composition after many pulses vs measured wall samples from published campaigns
  goal: Within 25%
- metric: Retention predictions vs the reference coupled code on held-out pulse sequences
  goal: Within 20%
- metric: Wall time for 1000 pulses on one 32-core CPU node
  goal: ≤ 12 hours
compute: Each pulse needs an erosion and deposition calculation, and the wall state must be carried from one pulse to the next. A thousand pulses take hours on a CPU node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Over many plasma pulses, the wall changes. Material is eroded from some places and deposited elsewhere, forming mixed layers that hold fuel and change the surface. The layers can grow thick, flake off, or trap more tritium than the bare wall.

Codes that model single pulses ignore these changes, and codes that follow the wall over a campaign usually simplify the erosion. The two effects feed back on each other, so they should be modelled together.

This problem asks for a model that follows the wall over a sequence of pulses, updating its thickness and composition, and that predicts the retention. It must match measured wall samples and a reference coupled code on held-out pulse sequences, and run a thousand pulses in about half a day.

## Why it matters

Wall and fuel-cycle teams plan maintenance and tritium inventory from the wall state. On day one, a team would run the model on the planned pulse schedule and see when the layer thickness reaches a threshold that requires a wall change.

## The benchmark

Status: **needed**.

Reference data are layer thicknesses and compositions from measured wall samples in published campaigns, and retention results from a reference coupled code on a public set of pulse sequences. A held-out set of pulse sequences is generated with a fixed seed after the model is frozen, and each is checked against the reference code.

The harness reports layer error, retention error and wall time on one 32-core CPU node.

## What exists today

Single-pulse erosion and deposition codes exist, and some campaign-scale models track the wall. Coupled codes that handle both over long sequences are costly and not always open. Honest status: each piece is known, but a coupled, validated model over full campaigns is not standard.

## Where to start

Start with a single-pulse erosion and deposition model, and track the wall state as a layered composition on a fixed grid. Couple it to a retention calculation, and check the feedback on simple sequences. Validate the layer thickness against one published campaign, and test on held-out sequences against the reference coupled code. Report which feedback terms matter most.

## What counts

A model that meets the layer and retention targets on held-out sequences, and runs a thousand pulses in twelve hours on one 32-core node, meets the goal. Partial credit goes to a model that matches the layer thickness but not the retention, or that covers a single wall material.
