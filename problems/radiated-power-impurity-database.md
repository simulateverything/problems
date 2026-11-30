---
id: radiated-power-impurity-database
title: Fast radiated-power table for tokamak impurities
short: A fast, open table of how much power each impurity radiates from hot plasma, for use in plasma scenario codes.
field: plasma
tags:
- radiated power
- impurities
- atomic data
- tokamak
- lookup table
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Scenario codes could include impurity radiation for any mix of impurities, without a separate atomic calculation for each run.
target:
- metric: Radiated power per impurity vs a detailed collisional-radiative reference, held-out temperature and density points
  goal: Within 10%
- metric: Time to build the full table for one element, one 16-core CPU node
  goal: ≤ 2 hours
- metric: Table reads into a standard scenario code without changes, pass/fail
  goal: Loads and runs
compute: Building the table is a set of many atomic calculations per element, which is light for a single element. The full table across elements needs a few CPU nodes for a day.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Impurities in a fusion plasma radiate power. The amount depends on the element, the charge state and the plasma temperature. Light impurities radiate most when the plasma is cool, and heavy ones radiate strongly across a wide range. Scenario codes need this radiated power at every step of a discharge.

The values come from atomic calculations that give the populations of each charge state and the emitted light. Detailed calculations are accurate but slow, and scenario codes need the answer for a grid of temperatures and densities.

This problem asks for a fast, open table of radiated power for the common impurities, built from atomic data and checked against a detailed reference. It must load into a scenario code without changes.

## Why it matters

Scenario codes use radiated power to predict whether a discharge will cool down or stay hot. On day one, a scenario team would swap in the new table and check how the predicted radiated power changes for a discharge with neon seeding.

## The benchmark

Status: **needed**.

Reference data are radiated power values from detailed collisional-radiative calculations on a public set of temperature and density points, and atomic data from public databases. A held-out set of points is generated with a fixed seed after the table is frozen, and each is checked against the detailed reference. The benchmark checks that the table loads into a standard scenario code.

The harness reports the radiated power error and the time to build the table on one 16-core CPU node.

## What exists today

Radiated-power tables for common impurities are available from several atomic codes and are used in scenario studies. Some tables are old, and most are not built with the same settings. Honest status: the tables exist and are reasonably accurate, but an open, reproducible table with stated errors for all common impurities is not standard.

## Where to start

Collect the atomic data for a few common elements from public databases, and build a collisional-radiative model for each charge state. Compute the radiated power on a grid of temperatures and densities. Compare against a detailed reference on held-out points, then publish the table with its error bars and the settings used.

## What counts

A table that meets the power target on held-out points, builds in two hours for one element, and loads into a standard scenario code meets the goal. Partial credit goes to a table that covers one element with the same accuracy.
