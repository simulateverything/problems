---
id: eos-causality-thermodynamics-checker
title: A validity checker for neutron star equation of state tables
short: A test suite that checks any proposed dense-matter table for causality, thermodynamic stability and a correct match to the outer crust.
field: nuclear
tags:
- equation-of-state
- validation
- neutron-stars
- causality
- thermodynamics
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Every published equation of state could be checked the same way before it is used, which would catch unphysical tables early.
target:
- metric: 'Detection of planted violations: fraction of 50 deliberately broken test tables flagged, from a blind set kept by benchmark keepers'
  goal: ≥ 95 %
- metric: 'False alarms: fraction of 50 valid published tables wrongly flagged, same test'
  goal: ≤ 2 %
- metric: Wall time to check one table with 10⁴ points, one 8-core laptop CPU
  goal: ≤ 10 s
- metric: 'Licence: OSI-approved, builds from source'
  goal: pass
compute: Simple checks on a table of pressure and energy density over a range of densities. Seconds on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A neutron star equation of state must obey a few basic rules. The speed of sound must not exceed the speed of light. The pressure must rise with density. The table must join smoothly to the outer crust at low density. Some published tables break these rules, and a broken table can give a neutron star with an impossible mass or radius. The ask is an open checker that reports every violated rule for a given table, with a clear explanation of each, and flags unphysical tables without rejecting valid ones. It should be tested on planted violations and on valid published tables.

## Why it matters

Anyone who builds or uses dense-matter tables needs a quick check before running a stellar calculation. On day one, a user runs the checker on their table and gets a list of rules it passes or fails.

## The benchmark

Status: **needed**.

Reference values come from a set of valid published tables and from a set of deliberately broken tables. Benchmark keepers hold back fifty broken tables as a blind set, and the author does not see them. The harness counts how many broken tables are flagged and how many valid tables are wrongly flagged, and times one check on a laptop CPU.

## What exists today

Some dense-matter tables are checked by their authors for causality and stability, but the checks are often ad hoc. Few groups publish a shared checker, and a standard set of planted test cases is not yet widely used.

## Where to start

Write the three checks for speed of sound, monotonic pressure and crust matching. Test each one on a few valid tables and on a planted violation. Then add the planted cases to a test set and measure the false alarm rate on valid tables. Keep the output human-readable.

## What counts

Meeting the target means passing all four lines. Partial credit goes to a checker that catches at least 80 % of planted violations with no false alarms on the valid tables.
