---
id: differentiable-stellar-structure-solver
title: Differentiable 1D stellar structure solver for model grids
short: A fast, open solver that builds star models and reports how each output changes when an input changes.
field: astrophysics
tags:
- stellar-structure
- ode-solver
- autodiff
- model-grid
- stellar-evolution
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Astronomers could fit star models to observations with gradient methods instead of brute-force grids, and test thousands of masses and compositions in an afternoon.
target:
- metric: Radius and luminosity along 1 M☉ and 5 M☉ tracks vs MESA, from the main sequence to core helium exhaustion
  goal: ≤ 1% error
- metric: Wall time for a 1000-model grid spanning 0.8–20 M☉, one 64-core CPU node
  goal: ≤ 10 min
- metric: Derivative of luminosity with respect to mass and metallicity, vs finite differences of the same solver
  goal: ≤ 1e-4 relative error
compute: Ordinary CPU work with a few gigabytes of memory. One model takes well under a second. The hard part is the numerical method, not the hardware.
starting_points:
- name: MESA documentation
  url: https://docs.mesastar.org
  note: The standard open 1D stellar evolution code, and the reference the solver has to match.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A star is a ball of gas that balances its own weight against the pressure inside it. Stellar structure codes solve a set of coupled equations for pressure, temperature, density, luminosity and composition, from the centre to the surface. Doing this for one star is quick. Doing it for a grid of thousands of masses, ages and chemical mixes is slow, and fitting a model to real measurements needs many such runs. Full evolution codes are accurate but large, and their outputs are hard to differentiate, so an optimiser cannot easily ask how a radius changes when the mass changes. The task is to build a compact 1D solver that matches a trusted code on the main sequence and giant branch, runs a grid in minutes, and returns exact or near-exact derivatives with respect to its inputs. Accuracy comes first. A fast model that drifts from the reference on the giant branch fails.

## Why it matters

Stellar population studies, exoplanet host characterisation and galactic archaeology all fit star models to data. A research group could run a full grid for a survey sample, then ask which inputs the fit is most sensitive to, on the same day.

## The benchmark

Status: **needed**.

Reference tracks come from MESA runs with published physics settings, for masses from 0.8 to 20 M☉ at solar and low metallicity. Half of the mass and metallicity values are held back and generated after the solver is frozen, so the solver cannot be tuned on them. The harness reports radius and luminosity error at matched ages, wall time for a fixed grid on a 64-core CPU node, and derivative accuracy against central finite differences of the solver itself.

## What exists today

MESA is the standard open 1D stellar evolution code. It is accurate across most of the Hertzsprung–Russell diagram but is large and slow to run in bulk. Automatic differentiation has been applied to simpler stellar models, which are fast but miss some physics. A solver that combines MESA-level accuracy on the main sequence and giant branch with cheap derivatives is not yet available as an open tool.

## Where to start

Begin with the four coupled structure equations in a Lagrangian mass coordinate. Use an adaptive mesh that clusters points near the surface and the core, and a Newton solver with a good initial guess from a previous model. Write the solver so that the same code runs in a differentiable framework, and check its derivatives against finite differences early. Compare every new physics term against MESA on a single track before adding the next one. Stop when the main-sequence tracks agree.

## What counts

Meeting the target means matching MESA to within 1% on the main sequence and giant branch and returning derivatives that agree with finite differences. Partial credit goes to a solver that passes the main-sequence test alone, or one that is fast but reaches only the first 1000 models.
