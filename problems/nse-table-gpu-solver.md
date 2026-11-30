---
id: nse-table-gpu-solver
title: A GPU solver for nuclear statistical equilibrium tables
short: A fast solver for the isotope mix that a very hot, dense plasma settles into, computed over a large grid of temperature and density.
field: nuclear
tags:
- nuclear-statistical-equilibrium
- tables
- gpu
- thermodynamics
- nucleosynthesis
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: Supernova and merger models could start from accurate equilibrium compositions everywhere on their temperature and density grid, rather than from approximate fits.
target:
- metric: Equilibrium mass fractions vs a reference NSE solver on 500 fresh temperature and density points, mean absolute error in mass fraction for isotopes above 10⁻⁴
  goal: ≤ 0.01
- metric: Wall time for a table of 200 temperatures by 200 densities, one H100 GPU
  goal: ≤ 10 min
- metric: Mass and charge conservation at every grid point, worst case relative error
  goal: ≤ 10⁻⁶
- metric: 'Licence: OSI-approved, builds from source'
  goal: pass
compute: A few hundred thousand small minimisation problems, each over a list of a few hundred nuclei. Fast on one GPU.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When matter is hot and dense enough, nuclear reactions are fast enough to reach equilibrium, and the mix of isotopes depends only on temperature, density and the electron fraction. This is called nuclear statistical equilibrium. A table of these mixes is used to start explosion models and to check networks. Computing one point means finding the mix that minimises the free energy subject to conservation laws. Existing solvers are slow for large grids. The ask is an open solver that fills a full table on a GPU, conserves mass and charge at every point, and matches a trusted reference solver on fresh points.

## Why it matters

Supernova and merger modellers need equilibrium compositions for the hot core of their simulations. On day one, a modeller generates a table on the grid they need and uses it as the starting state for a network run.

## The benchmark

Status: **needed**.

The reference is a trusted open NSE solver, run on fresh temperature, density and electron-fraction points that benchmark keepers hold back as a blind set. The author does not see those points or their outputs. The harness compares mass fractions above the threshold, checks conservation at every point, and times a 200 by 200 table on one H100 GPU.

## What exists today

Open NSE solvers exist and are widely used in astrophysics codes. They are accurate and well tested. For very large tables, the solve time per point limits how fine a grid can be, and GPU versions are uncommon.

## Where to start

Take the free energy of each nucleus from a standard partition function and a list of nuclei. Solve the minimisation with a damped Newton method on one grid point, and compare it with the reference. Then run one thread block per grid point. Check conservation at each point. Store the table in a format that the network codes already read.

## What counts

Meeting the target means passing all four lines on the blind points. Partial credit goes to a GPU solver that reproduces the reference mass fractions on a fixed grid and conserves mass at every point.
