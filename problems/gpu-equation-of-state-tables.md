---
id: gpu-equation-of-state-tables
title: Fast and accurate equation of state for stellar plasma
short: A quick way to compute the pressure and energy of hot, dense gas inside stars, accurate across many orders of magnitude.
field: astrophysics
tags:
- equation-of-state
- plasma-physics
- lookup-tables
- stellar-interiors
- gpu
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Stellar and supernova codes could evaluate the gas physics in every cell of a simulation without the cost that makes detailed tables the bottleneck.
target:
- metric: Pressure and internal energy error vs a high-precision reference EOS, density 10⁻⁸–10⁶ g/cm³, temperature 10⁴–10⁹ K
  goal: ≤ 0.1% in pressure
- metric: Evaluations per second over that range, one CPU core
  goal: ≥ 10⁷ per second
- metric: Evaluations per second, batched on one H100 GPU
  goal: ≥ 10⁹ per second
compute: Building the tables takes a few CPU-days on a cluster. Evaluation runs on a laptop or a single GPU. Memory is a few gigabytes for the tables.
starting_points:
- name: MESA documentation
  url: https://docs.mesastar.org
  note: Includes a widely used tabulated EOS for stellar interiors, the usual comparison point.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Inside stars and supernovae, gas can be a mix of ions, electrons, radiation, and partly degenerate electrons packed against each other. Its pressure and energy depend on density and temperature in ways that change from one regime to another. Every simulation needs these values in every cell, many times per time step. Current tables are accurate but slow to interpolate in some regimes and too coarse in others. The task is to build an equation of state that is physically complete over this range, smooth enough for numerical work, and fast enough that it does not dominate the run time. The reference values must be computed from a high-precision model and not from another table.

## Why it matters

Stellar evolution, core-collapse and white dwarf codes all need the equation of state in each zone. Better values near the boundary between degenerate and ideal gas improve the predicted stellar radii and the timing of ignition.

## The benchmark

Status: **needed**.

The reference is a high-precision free-energy model evaluated on a dense grid of density and temperature, including the regimes where the tables are weakest. A separate set of points, chosen randomly after the table is frozen, forms the test. The harness reports pressure and energy errors on those points and throughput on one CPU core and one GPU.

## What exists today

Widely used tabulated equations of state for stellar interiors give pressure errors well below 1% in most of the range. They can be slow to interpolate in the transition between gas and degenerate matter, and they need large tables. Few open implementations reach a 0.1% pressure error across the full range at high throughput.

## Where to start

Start with the ideal gas, radiation and electron–positron pair terms, which set most of the pressure. Add degeneracy through the Fermi–Dirac integrals, then Coulomb corrections for the ions. Store the free energy on a grid in logarithmic density and temperature and use a smooth interpolant with a derivative-consistent scheme. Test the derivatives against the reference before timing the code.

## What counts

Meeting the target means 0.1% pressure error across the full range at 10⁷ evaluations per second on one CPU core. Partial credit goes to a table that meets the error bound in the ideal and degenerate regimes only, or one that meets the speed target without the transition region.
