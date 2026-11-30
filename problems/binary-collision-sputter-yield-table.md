---
id: binary-collision-sputter-yield-table
title: Fast binary-collision sputter yield tables for wall materials
short: A fast open code that gives sputter yields across ion energies and angles for mixed wall materials, using a simple collision model.
field: plasma
tags:
- sputtering
- binary collision approximation
- wall materials
- yield table
- plasma-wall
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: Erosion codes could use yields for any wall alloy and ion mix from a table, without new calculations for each case.
target:
- metric: Sputter yield vs measured yields from published experiments, across energies and incidence angles
  goal: Within 25%
- metric: Time to build the full table for one material, one 16-core CPU node
  goal: ≤ 1 hour
- metric: Table reads into a standard erosion code without changes, pass/fail
  goal: Loads and runs
compute: A binary-collision run is light, and a table for one material takes under an hour on a small node. Mixed-material tables take longer.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When an ion hits a wall, it can knock atoms out of the surface. The number removed per ion, the sputter yield, sets how fast the wall erodes. It depends on the ion energy, its angle, and the material. Erosion codes need yields across a wide grid of these values.

The binary collision approximation treats each impact as a chain of two-body collisions. It is fast and widely used, but it is an approximation. It is accurate where collisions are well separated, and less reliable near the surface energy threshold.

This problem asks for an open binary-collision code that builds sputter yield tables for common wall materials and alloys. The tables must match measured yields on held-out energies and angles, and must load into an erosion code without changes.

## Why it matters

Wall materials teams and erosion code developers need sputter yields across many conditions. On day one, a team would build the table for a new alloy, and check the yields against its last laboratory test.

## The benchmark

Status: **needed**.

Reference data are measured sputter yields from published experiments on common wall materials across energies and angles. A held-out set of energies and angles is generated with a fixed seed after the code is frozen, and each yield is compared with the measured value at the nearest energy. The benchmark also checks that the table loads into a standard erosion code.

The harness reports yield error, table build time and load test on one 16-core CPU node.

## What exists today

Binary-collision codes for sputtering are established and used widely in fusion and surface science. They are fast, and tables for pure elements are common. Mixed-material yields and the surface-binding parameters are less well settled. Honest status: the method is mature, but open, validated tables for complex alloys are not standard.

## Where to start

Use an open binary-collision code with published surface binding energies for a pure element. Check the yields against measured values at normal incidence, then at oblique angles. Add a mixed-material treatment and test on alloys with published yields. Publish the table format and the error for each material.

## What counts

A table that meets the yield target on held-out energies and angles, builds in an hour on one node, and loads into a standard erosion code meets the goal. Partial credit goes to a table for one pure element that meets the target.
