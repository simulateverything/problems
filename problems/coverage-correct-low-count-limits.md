---
id: coverage-correct-low-count-limits
title: Coverage-correct upper limits for searches with very few events
short: When a search sees almost no events, the upper limit on a new signal must be stated carefully, and this tool produces limits that are right in the stated fraction of cases.
field: particle
tags:
- upper limit
- coverage
- low counts
- statistics
- confidence interval
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Searches with few events could publish limits whose coverage is known, so that claims of exclusion mean the same thing across experiments.
target:
- metric: Coverage of the 95 % upper limit on the signal strength, measured over 10⁶ fresh toy experiments across a grid of background rates from 0.1 to 10 events
  goal: ≥ 95 % at every point
- metric: Average excess of the limit over the exact result, averaged over the same grid, against the reference Feldman-Cousins construction
  goal: ≤ 5 %
- metric: Wall time for one limit with 10⁴ toy experiments, one 64-core CPU node
  goal: ≤ 1 s
compute: A CPU cluster for the toy experiments. An attempt is a few months of work, mostly testing.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A search for a new particle sometimes sees zero or very few events. The result is an upper limit on how large the signal could be, given the background. Physicists state this limit with a confidence level, which should mean that the true value lies below the limit in at least that fraction of repeated experiments. This is called coverage.

For small counts the usual approximations break down. Some methods are too conservative and give limits that are weaker than they need to be. Others undercover, so that the stated confidence is too high. Exact constructions exist, but they are slow to compute for many searches, and their results depend on subtle choices in how the ordering of outcomes is defined.

The task is to build a method that gives correct coverage across a range of background levels, and that stays close to the exact construction in the size of its limit.

## Why it matters

Search groups publish upper limits for small-count signal regions and for new-physics reinterpretations. On day one, a group could replace its limit method and check that the coverage holds at its background levels.

## The benchmark

Status: **needed**.

The reference is the exact Feldman-Cousins construction for Poisson counts with known background. Toy experiments are generated on a grid of background rates, and a fresh set is generated after the code is frozen for the final coverage test. The harness reports the coverage at each grid point and the average excess of the limit over the reference.

Timing is measured on one 64-core CPU node.

## What exists today

The Feldman-Cousins construction is the standard exact method for Poisson counting, and it is used in many published searches. It is slow for large numbers of searches and sensitive to how the grid is chosen. Faster approximations exist, but their coverage holds only in some regions of the grid, and a method that is fast and correct across the full range is not yet standard.

## Where to start

Implement the Feldman-Cousins construction for a single background value, and check its coverage with toy experiments. Then build a grid of background values and precompute the limits. Test a fast approximation against the exact result, and find the regions where its coverage falls. Use the results to choose an interpolation or a correction that keeps coverage correct, and test on a fresh set of toys.

## What counts

A solution meets the target if its coverage is at least 95 % at every grid point, its excess over the reference is at most 5 %, and it meets the timing goal. Partial credit is given for a method that keeps coverage correct over part of the grid, with the failing region reported.
