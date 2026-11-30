---
id: premixed-flame-turbulence-closure
title: Flame-turbulence model that transfers across turbulence levels
short: A model for how turbulence wrinkles and speeds up a premixed flame, valid across the range of flows an engine sees, not only the case it was tuned on.
field: fluids
tags:
- combustion
- turbulent-flames
- flame-speed
- premixed
- les
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Designers could predict flame speed and blow-off limits for a new burner from one set of tests, instead of re-tuning a model for each new geometry.
target:
- metric: 'Turbulent burning velocity accuracy: mean error vs direct numerical simulation, held-out turbulence intensities and pressures, on one 512-core CPU cluster'
  goal: ≤ 10% mean error
- metric: 'Turbulent burning velocity accuracy: mean error vs published burner measurements, held-out burner cases, on one 512-core CPU cluster'
  goal: ≤ 15% mean error
- metric: Wall time for a 10-million-cell premixed burner LES, one 512-core CPU cluster
  goal: ≤ 24 h
compute: Direct simulation reference data cost thousands of core-hours per flame set. Model development needs a modest cluster.
starting_points:
- name: OpenFOAM
  url: https://openfoam.org
  note: Open CFD toolbox in which a flame-speed model can be tested in a burner LES.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A premixed flame is one where fuel and air are mixed before they burn. In a turbulent flow the flame front is wrinkled, and the wrinkling makes the flame burn faster. Simulations cannot resolve the flame front across a whole engine, so models describe the effect of turbulence on the flame at the scale of the grid. The best known models were tuned on a few flames, and they often fail when turbulence, pressure or mixture changes.

The problem asks for a flame-turbulence model that predicts turbulent flame speed across a wide range of turbulence intensities, pressures and mixtures. It must reproduce direct simulations of small flames, and it must still agree with measurements on burners it has never seen.

## Why it matters

Engine and burner designers, and teams building large-eddy simulation codes. On day one they would use the model to predict flame speed and blow-off limits for a new burner geometry, and to choose which design to build.

## The benchmark

Status: **needed**.

Reference data come from direct numerical simulations of premixed flames at several turbulence levels, and from published measurements of turbulent flame speed on burners. Held-out part: turbulence intensities, Reynolds numbers and pressures not used in fitting, and burner cases kept out of the fitting process until the model is frozen. Reference hardware is a 512-core CPU cluster for the burner case. The harness reports mean flame speed error against both references and the run time.

## What exists today

Flame speed correlations and wrinkling models exist and are used in engine and gas turbine design. They are reasonable for the conditions they were fitted to. Across different pressures, fuels and turbulence levels, errors of tens of percent are common, and few models have been tested against a shared set of held-out flames.

## Where to start

Pick one fuel and one pressure, and gather or generate direct simulation data for a small range of turbulence intensities. Test an existing wrinkling-based flame speed correlation against that data. Build a model in which the unknown term is a function of dimensionless turbulence and flame parameters, and fit it on half of the cases. Test on the other half, then vary pressure and fuel. Document where the model fails and why.

## What counts

Meeting both accuracy targets on held-out cases earns full credit. A model that meets the direct simulation target at one fuel and one pressure earns partial credit.
