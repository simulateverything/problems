---
id: gas-cooling-rate-table-lookup
title: A fast, validated gas cooling lookup for simulations
short: A quick table lookup that tells a simulation how fast hot gas loses energy, checked against a careful calculation for every gas cell.
field: cosmology
tags:
- cooling
- gas-physics
- lookup-table
- hydrodynamics
- cosmology
difficulty: 23
benchmark: needed
status: open
reviewed: false
unlocks: Every simulation of gas in a large box could use a cooling model that is both fast and checked, which removes a common source of silent error.
target:
- metric: Largest error in log cooling rate vs a full line-by-line reference calculation, gas temperatures 10⁴ to 10⁸ K, on one 64-core CPU node
  goal: ≤ 0.05 dex
- metric: Time to evaluate cooling for 10⁸ gas cells in one step, one 64-core CPU node
  goal: ≤ 2 s
- metric: Cooling rate for a fixed set of gas states, identical across two compilers, pass/fail
  goal: 'pass: identical to floating-point tolerance'
compute: A CPU node for table building and tests. The reference calculation is the main cost, and it is run once.
starting_points:
- name: SWIFT
  url: https://swift.strw.leidenuniv.nl
  note: Cosmological simulation code with a documented cooling module, a useful base for interfaces.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Hot gas in a galaxy or a halo loses energy by emitting light. How fast it loses energy depends on its temperature, density and chemical makeup. Simulations need this cooling rate for every gas cell at every step, so the calculation has to be quick.

The usual approach is a lookup table, built from a detailed calculation, and interpolated in the simulation. Coarse tables are fast but can have errors that change the gas temperature in the wrong place. Fine tables are accurate but large, and they can slow the code through memory access.

The ask: a cooling lookup that is built from a careful reference, stays within a small error across the temperature range, and runs fast on a CPU node with reproducible results.

## Why it matters

Simulation groups need cooling to be correct before they can trust gas and star formation results. On day one, a team would switch to this table in a set of test boxes and check that their gas temperatures do not move.

## The benchmark

Status: **needed**.

The reference is a line-by-line cooling calculation with published atomic data, run on a 64-core CPU node. Test gas states are drawn from a set of simulation outputs, with the test chosen after the table is frozen. The harness reports the largest log error over 10⁴ to 10⁸ K, the time for 10⁸ gas cells on one node, and whether two compilers agree.

## What exists today

Cooling tables are used in most cosmological codes. They are built from published atomic data and cover the usual temperature and density ranges. Their errors are often checked on a few sample states rather than over the full range. Interpolation choices and table sizes differ between codes, which makes results hard to compare.

## Where to start

Begin with a reference calculation for a grid of temperatures and densities, and check its output against published cooling curves. Build a lookup table and measure the largest error over the full range. Try different table spacings and interpolation rules, and record the error and the table size for each. Time the lookup for a large set of gas cells on one node. Finally, test the result on gas states from a real simulation output.

## What counts

A solution meets the target when the error, time and reproducibility lines are all met. Partial credit goes to a table that meets the error line over a narrower temperature range, or one that meets the time line with a larger error.
