---
id: nse-composition-tables-hot-dense-matter
title: Fast nuclear statistical equilibrium tables for hot dense matter
short: A quick lookup table that tells a simulation which nuclei dominate hot, dense stellar matter, without solving a full reaction network.
field: astrophysics
tags:
- nuclear statistical equilibrium
- equation of state
- tables
- nucleosynthesis
- hot dense matter
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Simulations of explosions and mergers could set the starting composition of every hot cell from a table, and skip expensive solves in the regime where matter is close to equilibrium.
target:
- metric: Mass fraction error versus a full reaction-network solve at matched conditions, for species above 1 % mass fraction, on a held-out grid
  goal: ≤ 5 % relative
- metric: Table generation time for 10⁶ grid points, one 64-core CPU node
  goal: ≤ 1 hour
- metric: Lookup time per cell, one CPU core, including interpolation
  goal: ≤ 1 µs
compute: Building the table needs a few hundred core-hours on a CPU cluster. Checking it needs a set of full network runs at held-out points, which is a modest but real cost.
starting_points:
- name: XNet
  url: https://github.com/starkiller-astro/XNet
  note: A public nuclear reaction network that can serve as the reference for full-network comparisons.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Hot matter in stellar explosions and neutron-star mergers can be close to a state where nuclei are in balance with each other. In that state, the mix of nuclei depends only on temperature, density and the ratio of protons to neutrons. This is called nuclear statistical equilibrium, or NSE.

Simulations need this composition for every hot cell at every time step. Solving for it directly means handling a large set of nuclei and their reactions. Many codes instead use a table, but tables built for one code are often limited in range, coarse in grid spacing, or missing corrections that matter at high density.

The problem asks for a tool that builds an accurate, dense NSE table across the full range of temperature, density and electron fraction found in explosions and mergers. The table must also say when NSE no longer holds, so the simulation knows when to switch to a full network.

## Why it matters

Hydrodynamics groups use NSE tables as the first step of every hot-matter composition update. A reliable table lets them set initial abundances for network runs and decide where the network is needed. Astrophysicists also use the same table to check equation-of-state models.

## The benchmark

Status: **needed**.

Reference compositions come from full reaction-network solves run at matched temperature, density and electron fraction, using public network codes. The grid of points used to fit or build the table is separate from a held-out set of points chosen by the benchmark keepers after the code is frozen. The harness compares species above 1 % mass fraction and reports the worst-case error. It also times table generation on the stated CPU node.

## What exists today

Several research codes solve for NSE and build composition tables, and many simulation groups use them. Most tables are built for one code or one range of conditions, and their accuracy outside that range is often not documented. Dense coverage with non-ideal corrections and a clear flag for where NSE breaks down is not common. Errors of a few tens of percent in minor species are typical when tables are used far from their design range.

## Where to start

Start from a standard NSE solver that minimizes free energy over a set of nuclei, and check it against a full network at a few points. Then build the table on a grid that is finer where composition changes fast, such as near the switch from heavy nuclei to free nucleons. Use an interpolation scheme that keeps mass and charge conservation exact. Add a diagnostic that compares the NSE result to a short network step and flags cells where the two disagree. Publish the table format and the code that writes it, so that other groups can regenerate it for a new equation of state.

## What counts

A solution meets the target if it passes all three lines. Partial credit is given for a table that meets the accuracy line on a narrower range of conditions, and for a validated flag that correctly marks cells where NSE is not valid.
