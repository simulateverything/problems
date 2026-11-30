---
id: atomic-layer-deposition-cycle-simulator
title: Simulator for atomic layer deposition in high-aspect-ratio pores
short: A model of coating deep pores one atomic layer at a time, showing whether the far end of a pore gets as much coating as the entrance.
field: materials
tags:
- atomic-layer-deposition
- high-aspect-ratio
- conformal-coating
- kinetics
- thin-films
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Chip and membrane engineers could choose a dose and purge time for a deep trench before running a costly batch, because the model shows where coating will be thin.
target:
- metric: Growth per cycle against depth in a pore, against measured profiles from test structures
  goal: Error ≤ 5 % of local growth
- metric: Wall time for a 1:50 aspect ratio pore over 100 cycles, one 64-core CPU node
  goal: ≤ 1 hour
- metric: Saturation dose against measured values for held-out chemistries
  goal: Within a factor of 1.5
compute: A cluster node for each pore geometry. Training any learned rate parts needs a short set of reference reaction calculations.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Atomic layer deposition builds a film one layer at a time. A gas pulse reacts with the surface until all the sites are used, then a purge removes the extra gas, and a second pulse finishes the layer. Its main strength is coating deep trenches evenly, but in very deep pores the gas runs out before it reaches the bottom, and the film is thin there.

The balance between reaction and diffusion decides this. Simple models treat the pore as a single rate, but the real pattern depends on sticking, diffusion of the gas and the purge time.

The ask is a simulator that takes a pore shape, a precursor and the pulse and purge times, and returns the growth at each depth. It must match measured profiles, and it must predict how long a purge should be to clear the pore.

## Why it matters

Semiconductor process engineers and makers of filtration membranes would use it on day one. They would enter a pore shape and a pulse time, and read off the dose and purge needed to get an even coating at the bottom.

## The benchmark

Status: **needed**.

Reference data are measured growth profiles in trench and pore test structures from published ALD studies, with the geometry and process times recorded. The benchmark keepers hold back a held-out set of chemistries and aspect ratios that is not released.

The harness reports the growth error at each depth, the run time for the 1:50 pore on one 64-core CPU node, and the saturation dose error.

## What exists today

Analytical models of gas diffusion in pores describe the depth profile well for simple reactions, and they are fast. They struggle when sticking is strong or when the purge is incomplete. Detailed kinetic models exist for specific chemistries but are rarely open. No open tool is known to me that covers many chemistries and matches measured profiles across aspect ratios.

## Where to start

Start with an analytical model of surface reaction and gas diffusion in a cylindrical pore, and check it against a known closed-form profile. Add a sticking model, and compare with one measured trench profile. Then add the purge step with a simple gas clearance rule. Keep the chemistry as a table of sticking coefficients and saturation doses that can be replaced.

## What counts

Meeting the target needs the depth error, the run time and the saturation dose together. Partial results are a model that matches the closed-form profile, and one that matches a measured trench profile within the error limit.
