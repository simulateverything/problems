---
id: gpu-edge-fluid-solver-solps-match
title: GPU edge fluid solver that matches SOLPS-ITER profiles
short: A graphics-chip version of the standard tool for modeling the cool outer edge of a fusion plasma, checked against the reference code's results.
field: plasma
tags:
- edge plasma
- fluid
- gpu
- divertor
- solps
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Edge and divertor design scans could run on one workstation, so more design options get tested before a reference run is booked.
target:
- metric: Electron temperature and density at the outer midplane vs SOLPS-ITER, benchmark case, relative difference
  goal: ≤ 5 %
- metric: Peak target heat flux vs SOLPS-ITER on the benchmark divertor, relative difference
  goal: ≤ 10 %
- metric: Wall time for one converged steady-state run of the benchmark case, one 64-core CPU node
  goal: ≤ 1 h
compute: A 64-core CPU node for timing and one GPU for development. Reference runs come from SOLPS-ITER on a cluster.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The edge of a fusion plasma is cool, thin and dense compared with the core. Heat and particles flow along the open magnetic field lines into the divertor, which is the part of the vessel built to take that load. The edge sets how much heat reaches the walls and how the plasma reacts to fuel and impurities.

The standard tool for this is a fluid code coupled to a neutral-gas model. It solves a large set of coupled equations on a grid that follows the magnetic field. Each converged run takes hours on a cluster, which limits how many designs can be tried.

The problem asks for a solver for the edge fluid equations that runs on a GPU and reproduces the reference code's profiles and heat loads on a benchmark divertor case.

## Why it matters

Divertor designers and edge theorists need many runs to explore fuel, seeding and geometry options. On day one, a group could sweep a design space overnight and send only the best options to the full code.

## The benchmark

Status: **needed**.

The reference is a SOLPS-ITER converged run on a published benchmark divertor case, with its profiles and target heat fluxes. A second geometry is generated after the solver is frozen and held out. The harness compares profiles and target heat flux on both cases, run under the same boundary conditions, and times one converged run on one 64-core node.

## What exists today

SOLPS-ITER and similar edge codes are the established tools and are well checked against experiment. GPU work on edge fluid solvers exists in parts, but a complete code that covers the same physics and is checked across divertor geometries is not widely available. The cost of a converged run, not the physics, is what limits the number of designs studied.

## Where to start

Start with a single-species edge case and reproduce the reference midplane profiles. Then add the neutral model and the impurity species. Profile the sparse linear solves, since they usually dominate the time. Check particle and energy conservation at each step. Report the converged residual, not only the final profile, so readers can judge the result.

## What counts

A solver that meets the profile, heat flux and timing targets on the held-out geometry meets the problem. Partial credit goes to a solver that matches the reference on the base case, or to one that is fast but has been checked on only one divertor shape.
