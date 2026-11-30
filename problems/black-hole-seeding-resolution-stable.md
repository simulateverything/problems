---
id: black-hole-seeding-resolution-stable
title: Black hole seeding that holds up across resolutions
short: A rule for placing the first black holes in a simulation, so the number of black holes in each halo does not change when the box is run at a different resolution.
field: cosmology
tags:
- black-holes
- seeding
- resolution
- subgrid
- agn
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Black hole growth could be compared across simulation suites, because the seeds would no longer change with resolution.
target:
- metric: Number of black holes per halo above 10¹¹ solar masses when the resolution changes by 8 times, vs the highest-resolution run
  goal: ≤ 10% difference
- metric: Black hole mass function at z = 0 vs the highest-resolution run, measured on one 64-core CPU node
  goal: ≤ 0.2 dex in each bin
- metric: Overhead of seeding on each step, one 64-core CPU node
  goal: ≤ 1%
compute: A CPU cluster for the box runs. Seeding tests are cheap, since most of the cost is in the gas and gravity solvers.
starting_points:
- name: SWIFT
  url: https://swift.strw.leidenuniv.nl
  note: Cosmological simulation code with a black hole module, a useful base for testing seeding rules.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Supermassive black holes sit at the centres of most large galaxies. Simulations cannot form them from first principles, so they are placed as seeds in massive halos and then grow by eating gas. The seeding rule decides how many seeds exist and where they sit, and that choice sets how much growth can happen later.

Most seeding rules are written in terms of a halo mass threshold. At a different resolution, the same threshold can pick different halos, because the halo finder sees different objects. The number of seeds then changes with resolution, and so does the growth that follows.

The ask: a seeding rule whose black hole numbers and mass function stay within a set tolerance across resolutions, at a cost that is negligible compared with the rest of the run.

## Why it matters

Groups comparing black hole growth across simulation suites need seeds that do not depend on resolution. On day one, a team would run a suite at three resolutions with this rule and check that its black hole counts agree.

## The benchmark

Status: **needed**.

The reference is the highest-resolution run in the same suite, with the same initial conditions and seeds. Test boxes use seeds chosen after the rule is frozen. The harness reports the change in black hole counts per halo between resolutions, the mass function offset at z = 0, and the seeding overhead on one 64-core CPU node.

## What exists today

Seeding rules in large simulation projects are usually set by a halo mass threshold, with a second check on the halo's gas or star content in some cases. Their resolution dependence is tested in a few runs. Papers often report that black hole mass correlates with galaxy properties after the fact, but the count of seeds is not always shown at several resolutions.

## Where to start

Run the same box at three resolutions with a simple halo mass threshold, and count the black holes per halo at each one. Measure how the count changes with resolution. Replace the threshold with a rule that uses a resolution-independent quantity, such as a halo's mass in a fixed radius. Check the mass function at z = 0 against the highest-resolution run, and report the offset in each bin.

## What counts

A solution meets the target when the count, mass function and overhead lines are all met. Partial credit goes to a rule that meets the count line between two resolutions, or one that meets the mass function line at one resolution.
