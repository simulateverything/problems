---
id: radiative-agn-feedback-cosmological-box
title: Radiative AGN feedback with ray-traced light in a large box
short: A way to let light from growing black holes heat and ionise gas across a large simulated volume, following the light as it travels.
field: cosmology
tags:
- radiative-transfer
- agn-feedback
- ray-tracing
- cosmology
- gas-physics
difficulty: 84
benchmark: needed
status: open
reviewed: false
unlocks: The heating and ionisation from black holes could be modelled in full cosmological volumes, which would link black hole growth to the state of the gas across the box.
target:
- metric: Ionised fraction of gas near bright black holes vs a reference calculation with full radiative transfer on the same snapshot, one H100 GPU
  goal: within 10% in each cell
- metric: Gas temperature in the ionised region vs the same reference, one H100 GPU
  goal: ≤ 10% difference
- metric: Wall time for a 20 Mpc box with radiation from black holes, to z = 2, one node with 8 H100 GPUs
  goal: ≤ 1 month
compute: A GPU node for each box run. The reference calculations need a larger allocation and are run on a subset of snapshots.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Growing black holes emit ultraviolet light, which can ionise and heat the gas that surrounds them. In a simulation, that light has to be followed across the box as it is absorbed by gas in each direction. Ignoring it leaves the gas too cold and neutral near the black holes, which changes the cooling and the feedback that follows.

Following the light needs a radiative transfer solver, which tracks many rays through the gas and updates its ionised state. Such solvers are costly, and they must be run alongside the gas dynamics. Coarse ray sampling can give the wrong ionised region, and the error then feeds into star formation and black hole growth.

The ask: a radiative feedback method for black holes in a 20 Mpc box that matches full radiative transfer on a snapshot, and runs to z = 2 in a set time on one GPU node.

## Why it matters

Groups modelling how black holes shape the gas in their galaxies need the light from them. On day one, a team would run a box with this method and check which halos are heated by their nearest black hole.

## The benchmark

Status: **needed**.

The reference is a full radiative transfer calculation on the same snapshot, from a validated code, run on a larger allocation. Test snapshots come from runs with seeds chosen after the method is frozen. The harness reports the ionised fraction and temperature errors in the region near bright black holes, and the wall time to z = 2 for a 20 Mpc box on one node with 8 H100 GPUs.

## What exists today

Full radiative transfer codes exist for ionisation and heating from stars and quasars, and they are used on single snapshots and small volumes. Coupling them to a full cosmological run is rare, because the cost of following the light is high. Simplified ray-based or approximate treatments are used in some simulations, and their accuracy is tested on a few snapshots.

## Where to start

Take a single snapshot with a bright black hole and run full radiative transfer on it as the reference. Build a coarse ray-based solver and compare the ionised region and temperature. Find which ray sampling and update frequency reproduce the reference, and measure the cost of each. Couple the solver to a small box and check that the ionised regions persist over time. Then scale to the 20 Mpc box and report the wall time on the node.

## What counts

A solution meets the target when the ionised fraction, temperature and wall time lines are all met. Partial credit goes to a solver that meets the ionised fraction line on one snapshot, or one that meets the temperature line in a smaller box.
