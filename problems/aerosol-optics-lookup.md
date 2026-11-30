---
id: aerosol-optics-lookup
title: Fast optical properties of aerosol particles
short: A fast way to get how aerosol particles scatter and absorb light, from their size and chemistry, so that a model does not need a full calculation for each particle.
field: climate
tags:
- aerosol optics
- mie theory
- lookup table
- radiation
- aerosols
difficulty: 33
benchmark: needed
status: open
reviewed: false
unlocks: Climate models could compute aerosol effects on sunlight from their own particle sizes and mixtures, not from fixed tables.
target:
- metric: Extinction, single-scattering albedo and asymmetry parameter, against a full Mie or core-shell calculation on hidden particle mixtures (relative error)
  goal: ≤ 3 %
- metric: Aerosol direct radiative effect for a test set of profiles, against the full calculation (absolute error)
  goal: ≤ 0.3 W/m²
- metric: Cost per aerosol mode per column, one 64-core CPU node
  goal: ≤ 10 μs
compute: Small. Building the table takes a few CPU-days. Tests run on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Aerosol particles scatter and absorb sunlight. How much they do so depends on their size, their shape and what they are made of. Sea salt and sulphate scatter light strongly, while soot absorbs it. The total effect of aerosol on the energy budget depends on all of these.

Full calculations of the optics for every particle mix are accurate but too slow for a model. Models use tables or simple fits, which assume a particle shape and a fixed mixing state. The assumptions can give errors in aerosol forcing that matter for the energy balance.

This problem asks for a lookup or fast fit that gives the right optical properties over the range of sizes and mixtures a model simulates. It should match full calculations on hidden mixtures and give the right direct radiative effect.

## Why it matters

Climate modellers and atmospheric scientists would use it on day one to link the aerosol they simulate to the sunlight it changes. It would also help when comparing model aerosol forcing with satellite and surface measurements.

## The benchmark

Status: **needed**.

The reference is full Mie or core-shell calculations for a set of particle sizes, refractive indices and mixing states. The benchmark keepers hold back a hidden set of mixtures, generated after the lookup is frozen. The harness reports the optical property errors on the hidden mixtures, the direct radiative effect error on a test set of profiles and the cost of one mode on one 64-core CPU node.

## What exists today

Climate models usually use fixed optical tables for each aerosol type, with a simple dependence on humidity. Full calculations are standard in research but too costly for models. Core-shell and effective-medium approaches are used to handle mixing, and their errors are known to matter for absorbing aerosol.

## Where to start

Compute the optical properties for a grid of sizes and refractive indices with a full Mie code. Check the table's interpolation error before using it. Fit a dependence on humidity and mixing state, and test the fit on a held-back set of mixtures. Compute the direct radiative effect with the lookup and with the full calculation, and compare.

## What counts

Meets the target if all three lines pass on hidden mixtures. Partial credit for a lookup that passes the optics line for one aerosol type, or one that is accurate for scattering aerosols but not absorbing ones.
