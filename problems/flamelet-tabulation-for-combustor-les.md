---
id: flamelet-tabulation-for-combustor-les
title: Flamelet tables that let combustor simulations use detailed chemistry
short: A method that stores pre-computed flame structures in a table, so large gas turbine combustor simulations can use detailed chemistry at low cost.
field: fluids
tags:
- combustion
- flamelet
- les
- tabulated-chemistry
- gas-turbines
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Gas turbine teams could predict pollutant levels in a full combustor at the design stage, instead of relying on rough correlations or rig tests alone.
target:
- metric: Mean temperature error vs a detailed LES with full chemistry, held-out combustor operating point
  goal: ≤ 5%
- metric: Nitrogen oxide prediction vs measured exhaust concentration, held-out operating point
  goal: within 20% of measurement
- metric: Cost of a reacting combustor LES relative to a non-reacting run of the same mesh, 1000 cores on one CPU cluster
  goal: ≤ 1.5×
compute: Table generation takes days on a modest cluster. A combustor LES needs a few hundred to a few thousand CPU cores.
starting_points:
- name: OpenFOAM
  url: https://openfoam.org
  note: Open CFD toolbox with reacting-flow solvers that could host a tabulated chemistry model.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In a gas turbine combustor, fuel burns in a turbulent flow. Flames are thin, and the chemistry inside them involves hundreds of species. Resolving all of this in every cell is too costly for a full combustor. Flamelet methods take a different route. They compute the structure of simple one-dimensional flames ahead of time and store the results in a table. During the simulation, each cell looks up its chemistry using a few variables that describe mixing and the progress of reaction.

The difficulty is that the table must capture how the flame responds to turbulence, heat loss and pressure, while the full simulation stays within its cost. The problem asks for a table method, and an automatic way to build it, that predicts temperature and pollutant levels on a held-out combustor case.

## Why it matters

Gas turbine and aero-engine designers, and emissions engineers. On day one they would run a combustor with pollutant predictions to compare burner designs and check them against emissions limits before building a rig.

## The benchmark

Status: **needed**.

Reference data come from a detailed LES with full chemistry on the same combustor geometry, and from measured exhaust and temperature data in published combustor test studies. Held-out part: one operating point, chosen and frozen before tuning, that is not used to build the table. Reference runs use a CPU cluster. The harness reports mean temperature error, major species error and nitrogen oxide error at the held-out point, and the cost ratio against a non-reacting run.

## What exists today

Flamelet-generated manifold and related tabulation methods are used in research and in some industrial codes. They work well for premixed and diffusion flames at moderate conditions. Accuracy drops for strongly unsteady, partially premixed or heat-loss-affected flames, and nitrogen oxide and soot predictions are usually less reliable than temperature.

## Where to start

Start with a laminar counterflow flame. Generate a table of its structure over strain rate and mixture fraction using a detailed mechanism. Check that a simple premixed burner matches the detailed solution. Add a progress variable and a heat loss dimension, and build the table with a fast lookup. Couple the table to an open CFD solver on a simple test geometry and compare temperature. Only then move to the full combustor and the held-out operating point.

## What counts

All targets met earns full credit. A table that matches the detailed LES temperature within 5% on a simple burner, and reports nitrogen oxide error honestly on the combustor, earns partial credit.
