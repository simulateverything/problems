---
id: bondi-accretion-boost-calibration
title: A calibrated accretion rule for black holes in simulations
short: A rule that estimates how fast a black hole eats gas it cannot resolve, with a single calibrated factor that is checked against high-resolution runs.
field: cosmology
tags:
- black-holes
- accretion
- bondi
- calibration
- subgrid
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Black hole growth in large boxes would follow a rule that is calibrated and checked, not one chosen by eye.
target:
- metric: Black hole accretion rate vs a high-resolution reference that resolves the gas near the hole, for a set of isolated halos
  goal: within 0.3 dex
- metric: Black hole mass vs halo mass at z = 0 in a 100 Mpc box, vs an observed relation from public galaxy catalogs
  goal: within 0.3 dex
- metric: Wall time for a 100 Mpc box to z = 0, one 64-core CPU node
  goal: ≤ 1 week
compute: A CPU cluster for the box runs. High-resolution reference runs of single halos are a smaller but significant cost.
starting_points:
- name: IllustrisTNG
  url: https://www.tng-project.org
  note: A public simulation project with a documented black hole accretion model, useful as a point of comparison.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A black hole cannot be resolved in a box of tens of megaparsecs. The gas that falls onto it is much smaller than a cell. Simulations therefore estimate the accretion rate from the gas in the surrounding cell, using a Bondi-type formula that depends on the gas density and the sound speed.

The formula is known to underestimate growth in some conditions and to overestimate it in others. Most codes apply a boost factor to the rate to match observations. That single factor can absorb several effects at once, so it can fit one observation while missing others.

The ask: an accretion rule with a calibrated boost that matches high-resolution accretion rates for isolated halos, and reproduces the black hole mass relation in a large box.

## Why it matters

Black hole growth drives much of the feedback in large simulations. On day one, a team would run a box with this rule and compare the black hole masses with a published relation to see what the galaxies are doing.

## The benchmark

Status: **needed**.

The reference is a set of high-resolution runs of isolated halos that resolve the gas near the black hole, using seeds chosen after the rule is frozen. The black hole mass relation comes from public galaxy catalogs. The harness reports the accretion rate offset, the mass relation offset in a 100 Mpc box, and the wall time on one 64-core CPU node.

## What exists today

Bondi-type accretion with a boost factor is used in most large simulations. The boost is usually set by matching the black hole mass relation, which leaves the accretion rate itself untested. Some high-resolution studies have compared rates in isolated halos, and the results show offsets of more than an order of magnitude in some regimes.

## Where to start

Set up isolated halos at high resolution and measure the accretion rate near the black hole. Compare it with the standard Bondi estimate in the same halos. Find the conditions where the estimate is most wrong, and test a modified rule that depends on those conditions. Calibrate the rule on the isolated halos first, then check the black hole mass relation in a large box.

## What counts

A solution meets the target when the accretion, mass relation and time lines are all met. Partial credit goes to a rule that meets the accretion line in isolated halos, or one that meets the mass relation line with a boost factor that is clearly stated.
