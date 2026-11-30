---
id: weak-rate-tables-fine-grid
title: Weak-interaction rate tables on a fine temperature and density grid
short: A set of accurate tables for how fast neutrons turn into protons and back in hot matter, fine enough to use directly in simulations.
field: astrophysics
tags:
- weak interactions
- electron capture
- beta decay
- reaction rates
- tables
difficulty: 18
benchmark: needed
status: open
reviewed: false
unlocks: Explosion and merger simulations could use one trusted rate table for neutron-proton changes instead of rebuilding or interpolating coarse data for every run.
target:
- metric: Relative error in electron-capture and beta-decay rates versus a reference tabulation at held-out temperature, density and electron-fraction points
  goal: ≤ 10 % for rates above 10⁻³ s⁻¹
- metric: Interpolation time per cell, one CPU core
  goal: ≤ 0.5 µs
- metric: Table build time for a full grid, one 64-core CPU node
  goal: ≤ 6 hours
- metric: Licence of the code and tables
  goal: OSI-approved licence, builds from source
compute: Building the tables needs a few thousand core-hours. Checking them needs a few hundred nuclear-structure evaluations, which is modest.
starting_points:
- name: JINA REACLIB
  url: https://reaclib.jinaweb.org
  note: A widely used database of nuclear reaction rate fits, useful as a reference for rate values.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Stars and explosions change their neutron-to-proton balance through weak interactions. Electrons are captured by protons, and nuclei decay by emitting electrons or positrons. In hot, dense matter these rates depend strongly on temperature, density and the electron content of the gas.

Simulations need these rates for many nuclei at once, at every time step. Current tables are often coarse, are built for one set of conditions, or are missing the thermal states of excited nuclei that matter at high temperature. Interpolating between them can give jumps in the outcome that come from the table, not from the physics.

The problem asks for a tool that builds smooth, accurate rate tables over a fine grid of temperature, density and electron fraction. The tables must include thermal excitation of nuclei and must be easy to use in a hydrodynamics code.

## Why it matters

Groups that model core-collapse supernovae, neutron-star mergers and white-dwarf explosions use these rates to set how the composition of each cell changes. Better tables reduce artificial sensitivity to grid choices, which helps when comparing models.

## The benchmark

Status: **needed**.

Reference rates come from published tabulations of weak-interaction rates that are maintained by the nuclear astrophysics community. Part of the grid is held out by the benchmark keepers and chosen after the code is frozen, so the code cannot be tuned to those points. The harness reports the worst-case relative error for rates above the stated threshold. It also times interpolation on the stated CPU core.

## What exists today

Several groups publish tables of weak-interaction rates, and some are used in production codes. Most tables cover only a subset of nuclei or conditions, and the treatment of thermal excitations varies across sources. Tables are often combined in ad hoc ways, so differences between codes can be hard to trace to physics. Coverage and documentation are uneven.

## Where to start

Begin by collecting the existing rate sources and writing a single format that records each nucleus, its ground and excited states, and the conditions where a rate applies. Compare the sources on shared nuclei and make a list of the disagreements. Build the grid with spacing that is finer where rates change quickly. Use smooth interpolation in log space and check that it does not create spurious features. Write a validation script that reports errors on a held-out set, and publish the code so others can regenerate the tables when new measurements appear.

## What counts

A solution meets the target if it passes the accuracy, speed and licence lines. Partial credit goes to a table that meets the accuracy line for a single nucleus class, and to a documented comparison of the sources that identifies where they disagree.
