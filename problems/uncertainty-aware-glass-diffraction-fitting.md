---
id: uncertainty-aware-glass-diffraction-fitting
title: Uncertainty-aware fitting of glass structures to diffraction data
short: A tool that builds an atomic model of a glass that matches measured X-ray or neutron scattering, and reports how well each part of the model is known.
field: materials
tags:
- glass
- diffraction
- structure-fitting
- uncertainty
- x-ray-scattering
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Glass researchers could move from a scattering pattern to a set of atomic models with honest error bars, and see which features of the structure the data really support.
target:
- metric: Pair distribution function of the fitted model against measured X-ray and neutron data on held-out samples
  goal: Fit residual ≤ 2 % of peak height
- metric: Coordination numbers from the fit against values from a reference molecular dynamics model of the same glass
  goal: Error ≤ 0.2
- metric: Time for one fit of 5000 atoms, one 16-core CPU node
  goal: ≤ 2 hours
compute: A CPU node for each fit. Uncertainty estimates need several independent fits, which can run in parallel.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Scattering experiments on glasses give a single averaged picture of the atomic arrangement. The data show distances between atoms, but many different structures can give the same pattern. Reverse Monte Carlo fitting builds an atomic model that matches the data, but the answer depends on the random starting point, and it often gives structures that look plausible but are not unique.

A useful tool would fit many models at once, report the spread of the results, and show which features are constrained by the data and which are not. It would also combine the scattering data with a physical check, such as a reasonable energy or coordination.

The ask is a fitting tool that takes measured X-ray and neutron data for a glass, returns an ensemble of atomic models that match the data, and reports the uncertainty in coordination and in medium-range order.

## Why it matters

Experimental groups that study glasses for optics, electronics and energy storage would use it on day one. They would load their scattering data, fit the model, and check which structural features are robust enough to explain their measured properties.

## The benchmark

Status: **needed**.

Reference data are measured X-ray and neutron pair distribution functions from published studies of glass compositions, and coordination numbers from long reference molecular dynamics runs of the same glass. The benchmark keepers hold back a held-out sample and its data, which are not released. The harness reports the fit residual, the coordination error on the held-out sample, and the time for one fit on one 16-core CPU node.

## What exists today

Reverse Monte Carlo codes, such as the RMC++ family, fit atomic models to scattering data and are widely used. They give one model per run and do not report the spread across fits in a standard way. Combined X-ray and neutron fitting with an energy check is less common, and few open tools report the uncertainty of coordination numbers on held-out samples.

## Where to start

Begin with a simulated diffraction pattern from a known model, and check that the fitting recovers its coordination numbers. Add an energy term so that the fitted models stay physically reasonable. Run several fits from different starting points, and report the spread. Then fit one published glass with X-ray and neutron data, and hold back one sample for testing.

## What counts

Meeting the target needs the fit residual, the coordination error and the run time together. Partial results are a fit that recovers the coordination of a simulated model, and an ensemble that reports the spread for one published glass.
