---
id: gyrokinetic-surrogate
title: Fusion-plasma turbulence, ten thousand times faster
short: A reduced model of tokamak turbulence that agrees with full nonlinear gyrokinetic simulations to 20%, fast enough to design a reactor with.
field: plasma
tags: [gyrokinetics, turbulence, surrogate models, tokamak]
difficulty: 80
benchmark: needed
status: open
unlocks: Whole-device optimization of fusion reactors with turbulence predictions that are trustworthy, not just fast.
target:
  - metric: Heat and particle fluxes vs nonlinear gyrokinetics, held-out flux-tube cases
    goal: Median error ≤ 20%
  - metric: Same, on out-of-distribution cases
    goal: Median error ≤ 35%
  - metric: Steady-state profiles inside a transport solver, benchmark discharges
    goal: Within 10% of the gyrokinetic-driven result
  - metric: Cost
    goal: ≤ 1 second per flux evaluation on one GPU
compute: The reference database is the cost, tens of millions of CPU- or GPU-hours of nonlinear simulations. Some exist; the benchmark would reuse them where licences allow.
starting_points:
  - name: GX
    url: https://bitbucket.org/gyrokinetics/gx
    note: A GPU-native gyrokinetic code. Makes generating new reference cases much cheaper.
  - name: CGYRO
    url: https://gafusion.github.io/doc/cgyro.html
    note: Widely used nonlinear gyrokinetic code with a large user base.
  - name: TGLF
    url: https://gafusion.github.io/doc/tglf.html
    note: The standard quasilinear model. The baseline to beat on accuracy.
proposed_by: simulateverything
added: 2026-12-01
---

## The short version

A tokamak holds plasma hotter than the Sun's core inside a magnetic bottle. The bottle leaks. Small turbulent eddies carry heat out, and how fast they do it decides whether a reactor makes more energy than it uses.

The best predictions of that leak come from nonlinear gyrokinetic simulations. They are faithful and enormously expensive: one case can take a large chunk of a supercomputer allocation. Reactor design needs millions of cases. So designers use fast reduced models, which are good in the regimes they were tuned for and unreliable outside them.

This problem asks for a model that is as fast as the reduced ones and stays close to the full simulations, including in regimes it hasn't seen.

## The benchmark

Status: **needed**. The benchmark needs a database of nonlinear gyrokinetic results with a held-out split, a separate out-of-distribution set (new shapes, new collisionality, new species mixes), and a fixed transport-solver setup for the profile test. GPU gyrokinetic codes make adding fresh, never-published cases affordable, which keeps the held-out set honest.

## Where to start

- Physics-informed ML on top of quasilinear features generalizes better than learning fluxes from raw parameters.
- Active learning: let the model choose which expensive simulations to run next.
- Reduced nonlinear models, solved fast on GPUs, are an alternative to pure ML.

## What counts

A reproduced result meeting all four targets.
