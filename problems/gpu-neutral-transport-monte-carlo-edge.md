---
id: gpu-neutral-transport-monte-carlo-edge
title: GPU Monte Carlo neutral-gas solver for fusion edge plasmas
short: A graphics-chip version of the random-walk tool that tracks neutral gas atoms in a fusion plasma's edge, which cool the plasma and fuel it.
field: plasma
tags:
- neutrals
- monte carlo
- gpu
- edge plasma
- divertor
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Neutral gas and recycling could be modeled inside every edge scan, not only in a few expensive runs.
target:
- metric: Neutral density and ionization source vs EIRENE on the benchmark divertor case, relative difference
  goal: ≤ 10 %
- metric: Statistical error of the ionization source on the benchmark case, relative
  goal: ≤ 2 %
- metric: Wall time for the benchmark neutral solve, one H100 GPU
  goal: ≤ 5 min
compute: A few GPU-hours per case for development and checks. Reference solutions come from EIRENE runs on a cluster.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Neutral gas atoms in the edge of a fusion plasma are the fuel source, and they also cool the plasma when they ionize. Their density and motion set how much heat is radiated and how much fuel reaches the core. Neutrals fly far in some regions and hardly move in others, so the modeling must follow many individual particles.

Monte Carlo codes follow large numbers of neutral particles and collect the ionization and momentum sources from them. They are accurate, but the statistics need many particles, and the runs are often the slowest part of an edge simulation.

The problem asks for a GPU Monte Carlo neutral solver that matches a reference code on a benchmark divertor, with statistical errors small enough to feed a fluid edge code.

## Why it matters

Edge modelers and divertor designers use neutral sources to find where the plasma cools and detaches from the plate. On day one, a team could run the neutral model inside each design scan, rather than fixing it once.

## The benchmark

Status: **needed**.

The reference is an EIRENE run on a published benchmark divertor case, with neutral density and ionization source maps. A second geometry is generated after the solver is frozen and held out. The harness compares the maps on both cases, reports the statistical error of the ionization source, and times one solve on one H100.

## What exists today

EIRENE is the established neutral Monte Carlo code and is coupled to most edge fluid codes. It is well checked, and GPU work on neutral transport exists in parts. Its cost is set by the number of simulated particles needed for low noise, which trades speed against accuracy in ways that differ between geometries.

## Where to start

Start with a single benchmark case and reproduce the neutral density map. Build the particle tracking on the GPU with simple data layouts first. Use variance reduction to lower the noise in the ionization source for a given cost. Check the source balance, since a particle-tracking bug often shows up there. Report the particle counts used and the noise level at each setting.

## What counts

A solver that meets the density, source-error and timing targets on the held-out geometry meets the problem. Partial credit goes to a solver that matches the density map on the base case, or to one that is fast but has not been checked on a second geometry.
