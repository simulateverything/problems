---
id: lower-hybrid-current-drive-quasilinear-gpu
title: GPU quasilinear solver for lower hybrid current drive
short: A graphics-chip solver that computes how lower hybrid waves reshape the electron speed distribution to drive current in a fusion plasma.
field: plasma
tags:
- lower hybrid
- current drive
- quasilinear
- gpu
- fokker-planck
difficulty: 38
benchmark: needed
status: open
reviewed: false
unlocks: Current drive profiles could be planned for each scenario, with the electron distribution updated in the loop.
target:
- metric: Driven current density profile vs a reference quasilinear Fokker-Planck code on benchmark plasmas, relative difference
  goal: ≤ 5 %
- metric: Total driven current vs the reference, held-out plasma, relative difference
  goal: ≤ 5 %
- metric: Wall time for one current drive calculation, one H100 GPU
  goal: ≤ 1 min
compute: One GPU for development and timing. Reference calculations come from an established quasilinear code run on a workstation or cluster.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Lower hybrid waves push electrons along the magnetic field, so that a net current flows. The size and location of the current depend on how the waves spread the electron speed distribution, which in turn depends on the density, temperature and wave spectrum. The distribution is kinetic, and it is changed by the same waves that drive the current.

A quasilinear calculation handles this by treating the waves as a diffusion in speed space, coupled to the electron distribution. The calculation is repeated at each radius and time step. Standard codes do it on CPUs, which makes scenario scans slow when the wave spectrum or the plasma changes.

The problem asks for a GPU quasilinear solver that gives the current drive profile and total current, and matches a reference code on held-out plasmas.

## Why it matters

Current drive planners need the driven current profile for each scenario, and the profile sets where the current is and how stable the plasma is. On day one, a team could plan a current drive scenario in minutes, rather than running a long code overnight.

## The benchmark

Status: **needed**.

The reference is driven current profiles from an established quasilinear Fokker-Planck code on a set of benchmark plasmas and wave spectra. The held-out plasma is generated after the solver is frozen. The harness compares the current density profile and the total current on that plasma, and times one calculation on one H100.

## What exists today

Quasilinear current drive codes are standard in planning and match experiment well in many cases. They run on CPUs and take minutes to hours per scenario depending on the resolution. GPU versions of the Fokker-Planck solver exist in parts. Their checks across many wave spectra and plasma conditions are limited.

## Where to start

Start with a single radius and a simple density and temperature profile, and reproduce the reference current density. Add the full radial profile and check the total current. Use an implicit solver in speed space, since the diffusion sets the time step. Profile the matrix solves. Report the wave spectra for which the solver departs from the reference.

## What counts

A solver that meets the profile, total current and timing targets on the held-out plasma meets the problem. Partial credit goes to a solver that matches the current at one radius, or one that matches the total current but not the profile.
