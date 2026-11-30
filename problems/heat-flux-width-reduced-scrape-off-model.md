---
id: heat-flux-width-reduced-scrape-off-model
title: Reduced model of the divertor heat-flux width
short: A quick model of how narrow the stripe of heat is on a fusion reactor's divertor plate, for any machine and operating point.
field: plasma
tags:
- scrape-off layer
- heat flux width
- divertor
- reduced model
- tokamak
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Divertor heat loads for a new machine could be estimated in minutes, before the full edge code is set up.
target:
- metric: Heat flux decay length (lambda q) vs SOLPS-ITER or a measured value, held-out machines, relative error
  goal: ≤ 20 %
- metric: Peak divertor heat flux vs SOLPS-ITER, held-out cases, relative error
  goal: ≤ 30 %
- metric: Time per case, one laptop CPU
  goal: ≤ 1 s
compute: CPU time for the model. Reference data comes from edge code runs on a cluster and from published machine measurements.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most of the heat leaving a fusion plasma flows along a thin layer of open field lines and lands on a small strip of the divertor. The width of that strip, called the heat flux decay length, decides how hot the plate gets. A narrow stripe can damage the plate, even when the total power is acceptable.

The width is set by turbulent and drift effects in the edge that are hard to predict. Empirical scaling laws fitted to past machines give a rough value, but they can be far off for new shapes or operating points that the fit did not cover.

The problem asks for a reduced model of the heat-flux width that is faster than the edge codes and matches them on machines it was not fitted to.

## Why it matters

Divertor designers need the peak heat load early, to choose materials and cooling. On day one, a team could screen many candidate machines and operating points and flag the ones with a dangerous heat load.

## The benchmark

Status: **needed**.

The reference is a set of SOLPS-ITER or EMC3-EIRENE runs for different geometries and operating points, plus measured widths from existing machines where the data is public. The held-out machines and operating points are generated after the model is frozen. The harness reports the relative error in the decay length and the peak heat flux, and times one case on one laptop CPU.

## What exists today

Empirical scaling laws for the heat-flux width are widely used in design studies. They are fitted to a set of machines and are reliable near the fitted range. Edge codes give more detail but cost far more per run. Reduced models that cover a wide range of geometry, and that have been tested on held-out machines, are not well established.

## Where to start

Start from the existing scaling laws and check how they do on the reference set. Find the cases where they fail, and see whether a physical variable, such as the power crossing the separatrix or the connection length, explains the failure. Fit any new term on part of the reference set and keep the rest for testing. Report the machines where the model is least accurate.

## What counts

A model that meets the decay-length, peak-heat-flux and timing targets on the held-out machines meets the problem. Partial credit goes to a model that beats the standard scaling law on the reference set, or one that is accurate on a single machine family only.
