---
id: edge-localized-mode-heat-load-model
title: Predictor of heat loads from edge-localized mode bursts
short: A model of the periodic bursts that blast heat and particles out of a fusion plasma's edge, and of how much of that load reaches the divertor.
field: plasma
tags:
- elm
- edge instability
- divertor
- heat load
- reduced model
difficulty: 78
benchmark: needed
status: open
reviewed: false
unlocks: Divertor and wall lifetime estimates could include the bursts directly, instead of applying a safety factor to steady loads.
target:
- metric: Energy loss per burst vs measured values on held-out public discharges, relative error
  goal: ≤ 30 %
- metric: Peak divertor heat flux during a burst vs the reference nonlinear MHD and edge code, held-out case, relative error
  goal: ≤ 40 %
- metric: Time per burst estimate, one 64-core CPU node
  goal: ≤ 1 min
compute: Nonlinear MHD and edge simulations on a cluster to build the reference set, plus public measured discharge data. The final model runs on a CPU node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many tokamak discharges with high confinement have a repeating instability at the plasma edge. Each burst, called an edge-localized mode or ELM, releases a share of the stored energy in a few milliseconds. The energy lands on the divertor and walls in a short, intense pulse that can erode the surface.

The size of each burst depends on the pedestal, the magnetic shape and the way the instability grows and then crashes. Nonlinear simulations can follow the crash, but they are costly and work only for a few cases. Simple scaling laws give the energy loss roughly, but do not say how the heat reaches the divertor.

The problem asks for a model that predicts the energy lost per burst and the peak divertor load, checked against measured and simulated bursts it was not built from.

## Why it matters

Divertor and wall designers need the peak burst load to set material limits and lifetime. On day one, a team could assess whether a candidate discharge would exceed those limits, and how much the operating point would need to change.

## The benchmark

Status: **needed**.

The reference is measured energy loss and divertor heat flux from public discharges, and a set of nonlinear MHD and edge crash simulations for a few shapes. The held-out discharges and simulations are chosen before the model is built, and a further set is generated after the model is frozen. The harness reports the energy and peak-load errors and times one estimate on one CPU node.

## What exists today

Scaling laws for ELM energy loss are widely used and give rough values. Nonlinear MHD codes can follow the crash and the energy release, and edge codes can estimate the divertor load, but neither is fast enough for scans. Reduced models that link both steps and are tested on held-out discharges across devices are not established.

## Where to start

Start from the standard scaling law for the energy loss and check its residuals on the public discharges. Then add a term for the divertor load, using the simulation set for the spreading of heat. Keep a held-out set of discharges from the start. Report the regimes where the model fails, especially small ELMs and high-density cases, and say how much data supports each one.

## What counts

A model that meets the energy, peak-load and timing targets on the held-out discharges meets the problem. Partial credit goes to a model that predicts the energy loss on the public set but not the divertor load, or one that is accurate on a single device.
