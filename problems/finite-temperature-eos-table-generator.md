---
id: finite-temperature-eos-table-generator
title: A thermodynamically consistent finite-temperature equation of state table
short: A generator for tables of pressure, energy and composition in hot dense matter, used as input by supernova and merger simulations.
field: nuclear
tags:
- equation-of-state
- finite-temperature
- supernova
- tables
- thermodynamics
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Supernova and merger codes could use a documented table whose thermodynamic derivatives are smooth and consistent, and users could rebuild it when the nuclear model changes.
target:
- metric: 'Thermodynamic consistency: worst relative mismatch between pressure from the free energy and pressure from the table derivatives, on a grid of 500 fresh points'
  goal: ≤ 10⁻⁴
- metric: 'Cold neutron star limit: pressure vs the zero-temperature calculation at the same density and proton fraction, mean relative error'
  goal: ≤ 1 %
- metric: Wall time for a table of 200 densities by 100 temperatures by 50 proton fractions, one 64-core CPU node
  goal: ≤ 24 h
- metric: 'Supernova test: shock radius vs a reference run with a published table on 5 fresh progenitor models, mean relative error'
  goal: ≤ 5 %
compute: A large grid of free energy evaluations, each involving a sum over nuclear and particle contributions. Hours to a day on a CPU node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Supernova and merger simulations need pressure, energy and composition for hot, dense matter at every point they visit. The simulations use these values in a table, and they are sensitive to small errors in the derivatives of the table. If the table is not thermodynamically consistent, the simulated shock can behave differently. Some tables in use are fixed and hard to rebuild. The ask is an open generator that builds a table from a documented nuclear model, checks consistency across the whole grid, and reproduces the cold limit. It must also perform in a supernova test against a reference run.

## Why it matters

Supernova and merger modellers depend on these tables for every time step of a simulation. On day one, a modeller rebuilds the table with a new nuclear model and runs the test case to see how the result changes.

## The benchmark

Status: **needed**.

Reference values come from the cold neutron star limit and from a zero-temperature calculation, and from a supernova test run with a published table. Fresh grid points and five fresh progenitor models are held back by benchmark keepers as a blind set, and the author never sees them. The harness checks consistency and the cold limit, and it times the table build on one 64-core CPU node.

## What exists today

Several finite-temperature tables are published and used by supernova codes. They are well tested, but their derivatives can be inconsistent on fine grids, and they are hard to rebuild for a new nuclear model. Few tables come with a published consistency test over the full grid.

## Where to start

Start with a single nuclear model and a grid of densities and temperatures at one proton fraction. Compute the pressure from the free energy, and check it against the table derivatives. Then add proton fractions and check the cold limit. Add the supernova test once the table is consistent.

## What counts

Meeting the target means passing all four lines on the blind points and progenitors. Partial credit goes to a generator that passes the consistency line and the cold limit line for one nuclear model.
