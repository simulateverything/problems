---
id: fast-seawater-equation-of-state
title: A fast and exact formula for seawater density
short: A fast routine that works out the density of seawater from its temperature, salinity and pressure, with exact derivatives for ocean models.
field: climate
tags:
- seawater
- equation of state
- teos-10
- density
- numerical methods
difficulty: 12
benchmark: needed
status: open
reviewed: false
unlocks: Ocean models could compute density and its derivatives at every grid point without slowing down, which keeps the physics of the water correct.
target:
- metric: Density and its derivatives, against the reference equation of state on a set of hidden temperatures, salinities and pressures (relative error)
  goal: ≤ 10⁻⁹
- metric: Wall time for 10⁸ calls, one 64-core CPU node
  goal: ≤ 5 s
- metric: 'Pass or fail: derivatives agree with finite differences of the density over the full range'
  goal: Pass
compute: Weeks of work on a laptop. The reference is a published formula with public coefficients.
starting_points:
- name: TEOS-10
  url: https://www.teos-10.org
  note: The standard seawater property package. Its formulas are the reference for this problem.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The density of seawater depends on its temperature, salinity and pressure. Ocean models use density at every grid point, every time step, to decide whether water is stable or sinks. Errors in density, or in its slopes, can create spurious mixing and wrong currents.

The standard formula for seawater is a long polynomial with many terms. It is accurate, but it is costly to evaluate and its derivatives are not always consistent with the formula. Models use simplified versions that drop terms or use approximate slopes.

This problem asks for a fast routine that evaluates seawater density and its derivatives to the precision of the reference formula, with derivatives consistent with the formula, and that runs quickly on a whole model grid.

## Why it matters

Every ocean model uses this formula, so a faster or more consistent version would be used on day one in almost any ocean code. It removes a small source of error that spreads through mixing and circulation.

## The benchmark

Status: **needed**.

The reference is the published seawater equation of state with its official coefficients, evaluated on a grid of temperatures, salinities and pressures. A hidden set of points, drawn from the full range and generated after the routine is frozen, is held back by the benchmark keepers. The harness reports the relative error on values and derivatives, the derivative check and the time for 10⁸ calls on one 64-core CPU node.

## What exists today

The reference seawater formula is widely used and is the standard in oceanography. Ocean models use either the full formula or simpler approximations. Fast versions exist, but their derivatives are often approximate. A routine that is exact to the reference and cheap to evaluate across a model grid is not widely used.

## Where to start

Implement the reference formula and check it against published test values. Build a fast version by reorganising the polynomial and using precomputed powers of temperature, salinity and pressure. Derive the derivatives analytically and check them against finite differences. Vectorise the routine over grid points.

## What counts

Meets the target if all three lines pass on the hidden points. Partial credit for a routine that matches the reference values but not the derivatives, or one that is exact but misses the time goal by up to three times.
