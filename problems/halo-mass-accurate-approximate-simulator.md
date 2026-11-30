---
id: halo-mass-accurate-approximate-simulator
title: An approximate simulator that gets halo masses right
short: A fast approximate simulator that places dark matter halos at the right masses, so the counts of big galaxy clusters agree with full simulations.
field: cosmology
tags:
- approximate-simulator
- halo-mass-function
- halos
- n-body
- surveys
difficulty: 64
benchmark: needed
status: open
reviewed: false
unlocks: Galaxy cluster counts could be predicted for many cosmologies at low cost, which would sharpen the cluster tests of dark energy.
target:
- metric: Halo mass function between 10¹³ and 10¹⁵ solar masses vs a full N-body reference with the same initial conditions, measured on one 64-core CPU node
  goal: ≤ 2%
- metric: Halo mass function error across 20 cosmologies not used in tuning, vs full N-body references
  goal: ≤ 3% in every case
- metric: Wall time for a 1024³ particle box with halo finding, one 64-core CPU node
  goal: ≤ 1 h
compute: A CPU node per box. Full N-body references for tuning and testing are the main cost, and they can be shared across users.
starting_points:
- name: Quijote simulations
  url: https://quijote-simulations.readthedocs.io
  note: Public suite of N-body simulations for many cosmologies, useful as a test set.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Cluster counts depend on the number of halos above a given mass. This halo mass function is one of the main tools for testing dark energy. Approximate simulators get the large-scale clustering right but often misplace the masses of the largest halos, which is where the cluster test is most sensitive.

The errors come from the way mass is assigned to particle groups, from the number of time steps, and from the coarse grid. Fixing them means tuning the approximation against full runs, and checking that the tuning holds for cosmologies that were not used to set it.

The ask: an approximate simulator whose halo mass function matches full N-body runs above 10¹³ solar masses, for cosmologies not used in tuning, at a low cost per box.

## Why it matters

Teams using cluster counts to test dark energy need many cosmologies at low cost. On day one, a group would run a grid of approximate boxes over a range of dark energy models and compare the cluster counts they predict.

## The benchmark

Status: **needed**.

The reference is a set of full N-body runs with the same initial conditions, from a validated code. Tuning uses one set of cosmologies, and testing uses 20 others chosen after the simulator is frozen. The harness reports the halo mass function error in the mass range, the worst case across the test cosmologies, and the wall time with halo finding on one 64-core CPU node.

## What exists today

Approximate simulators are good at large-scale clustering and are widely used. Their halo mass functions have been checked against full runs for a few cosmologies, and tuned versions exist. Errors for the largest halos are usually larger than for the bulk of the mass range, and tests across many cosmologies are rarely published in one place.

## Where to start

Start with a public approximate simulator and build a set of full N-body references at a few cosmologies. Measure the halo mass function error against the references, and find which settings drive the error for the largest halos. Tune the time steps, the grid and the mass assignment on the tuning set. Then check the errors on the held-out cosmologies and keep the worst case in view.

## What counts

A solution meets the target when the halo mass function, worst-case and wall time lines are all met. Partial credit goes to a simulator that meets the halo line on a single cosmology, or one that meets the worst-case line for a narrower mass range.
