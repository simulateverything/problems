---
id: gpu-one-dimensional-flame-solver
title: Open one-dimensional laminar flame solver that runs on a GPU
short: A fast solver for the simplest flame, a flat laminar flame, so chemists can test fuel models in minutes rather than hours.
field: fluids
tags:
- combustion
- flames
- gpu
- chemical-kinetics
- laminar-flames
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Chemists could screen hundreds of fuel mechanisms overnight and keep only those that predict flame speeds well, before any turbulent simulation is run.
target:
- metric: 'Laminar burning velocity accuracy: error vs Cantera on the same mechanism, 500 held-out conditions, reference run on one laptop CPU'
  goal: ≤ 0.5% error
- metric: Wall time for one premixed flame, 200-species mechanism, one laptop CPU
  goal: ≤ 60 s
- metric: Wall time for a 500-flame sweep, one H100 GPU
  goal: ≤ 10 min
compute: A laptop for development. A GPU node for screening sweeps of hundreds of flames.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A laminar flame is a thin, steady flame in a smooth gas stream with no turbulence. Its speed and the structure of its reaction zone depend on the chemistry. Researchers use these flames to check fuel models, because the geometry is simple and the answer is well defined. A modern detailed mechanism can have hundreds of species and thousands of reactions, so one flame can take minutes on a CPU, and sweeps over many conditions become slow.

The problem is to write an open solver that finds the flame speed and profiles from the mechanism and transport data, with its core run on a GPU. It must converge reliably across a wide range of pressures and mixture ratios, including lean and rich flames, and must agree with a trusted reference solver.

## Why it matters

Fuel chemists and combustion model developers. On day one they would rank a new fuel mechanism by how well it predicts flame speeds over a range of mixtures, and find which reactions need better rate data.

## The benchmark

Status: **needed**.

Reference values come from Cantera, run on the same mechanism and transport data. Held-out part: 500 conditions of pressure, temperature and mixture ratio, chosen and frozen after the solver is written, including lean and rich mixtures not in the development set. Reference hardware is one laptop CPU for the single flame and one H100 GPU for the sweep. The harness reports the largest relative flame speed difference and whether each flame converges.

## What exists today

Cantera and similar codes solve 1D flames reliably on a CPU and are the standard reference. Batched chemistry has been explored on GPUs, but few well-tested open GPU solvers for full laminar flames are known. Convergence is the main difficulty: rich or high-pressure flames can fail without good initial guesses.

## Where to start

Begin by reproducing a single methane-air flame on a CPU with Cantera and recording its profiles. Then write a Newton solver for the steady equations on a fixed grid, using the Jacobian of the discretized problem. Add grid refinement and continuation from a nearby solved flame to improve convergence. Port the Jacobian assembly and linear solve to the GPU, and batch many flames together. Test a larger mechanism only after methane matches the reference to the target tolerance.

## What counts

All three targets met earns full credit. A solver that matches the reference on lean and stoichiometric flames for one mechanism earns partial credit.
