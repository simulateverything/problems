---
id: gpu-flux-tube-gyrokinetic-solver
title: A GPU flux-tube gyrokinetic solver that matches the CPU codes
short: A graphics-chip version of the standard tool for predicting turbulent heat loss in a fusion plasma, checked point by point against the original.
field: plasma
tags:
- gyrokinetics
- gpu
- turbulence
- fusion
- flux-tube
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Scans of heat loss over many plasma shapes and temperatures could run on one workstation, not in a cluster queue.
target:
- metric: Linear growth rate and time-averaged ion heat flux vs GENE, Cyclone base case, relative difference
  goal: ≤ 2 %
- metric: Nonlinear heat flux vs GENE on five shaped-geometry flux-tube cases not used in development, relative difference
  goal: ≤ 5 %
- metric: Wall time for one nonlinear Cyclone base case run at the benchmark resolution, one H100 GPU
  goal: ≤ 10 min
compute: One H100 GPU for development and timing, plus a few hundred GPU-hours of validation runs. Reference runs come from GENE on a CPU cluster.
starting_points:
- name: GENE
  url: https://genecode.org
  note: The reference gyrokinetic code. Its test cases define what matching means.
- name: GX
  url: https://bitbucket.org/gyrokinetics/gx
  note: An existing GPU-native gyrokinetic code. Useful to read before starting from scratch.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A fusion reactor loses heat when small swirls in the hot plasma carry it outward. Gyrokinetic codes simulate those swirls in a thin tube of plasma that follows one magnetic field line. The standard codes do this well, but each nonlinear run takes many CPU-hours, so scientists can only check a few dozen plasma conditions at a time.

A graphics processor (GPU) can run many of the same calculations at once, which suggests a much faster solver. The hard part is the physics. A GPU version that is quick but gets the heat flux slightly wrong is useless, because the answer decides how large a reactor must be.

The problem asks for a GPU solver for the flux-tube model that reproduces the reference code's growth rates and heat fluxes, and runs a standard case in minutes on one card.

## Why it matters

Plasma physicists use flux-tube codes to scan turbulent heat loss across temperature, density and magnetic shape. On day one, a group could run a full scan of a new reactor design overnight and see which settings are worth a full simulation.

## The benchmark

Status: **needed**.

The reference is the Cyclone base case, a standard ion-temperature-gradient test with published GENE and GS2 results, plus the GENE runs on the held-out shaped cases. The shaped cases are generated after the solver is frozen, so they were not used in development. The harness re-runs GENE on the same inputs on a CPU cluster and compares growth rates and time-averaged heat flux.

The timing test runs on one H100 at a fixed resolution that the benchmark specifies. Results are reported with the resolution and the time window used for averaging.

## What exists today

GENE, GS2 and GKW are mature CPU codes that many groups trust. GX is a GPU-native code, and some GENE work has moved toward GPUs, but each version covers a different subset of the physics and has been checked against a different set of cases. How closely a GPU port matches the reference across the full parameter range is not settled in public results. Expect to do the checking yourself.

## Where to start

Begin with the Cyclone base case and match linear growth rates first, since they are cheap to compare. Then add the nonlinear heat flux and check the time trace after the initial transient. Read GX to see how a GPU layout for the field and velocity-space arrays has been done before. Profile early, because the collision operator and the velocity-space integrals often dominate. Keep a table of every case you tested, including the ones that failed, and publish it with the code. A port that matches on five cases and drifts on the sixth should say so.

## What counts

A solver that meets the linear and nonlinear accuracy targets and the timing target on the held-out cases meets the problem. Partial credit goes to a correct linear solver, a nonlinear solver that matches on the base case only, or a GPU run that is correct but misses the timing target.
