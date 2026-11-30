---
id: in-situ-exascale-halo-finding
title: In-situ halo finding that keeps pace with exascale output
short: A halo finder that runs inside the simulation as it goes, so catalogs are made without writing every particle to disk.
field: cosmology
tags:
- in-situ
- halo-finder
- exascale
- catalogs
- io
difficulty: 67
benchmark: needed
status: open
reviewed: false
unlocks: Halo catalogs could be made for every step of a huge run without a full storage cost, which would open new time-resolved studies.
target:
- metric: Halo mass function vs an offline reference finder on the same snapshots, mass range above 10¹² solar masses
  goal: ≤ 1% difference
- metric: Added run time from in-situ halo finding relative to the simulation step, 1024 GPUs
  goal: ≤ 5%
- metric: Halo catalog size written per snapshot relative to the full particle output, 1024 GPUs
  goal: ≤ 1%
compute: A large GPU cluster for the simulation itself, with the finder added to each node. Offline references run on a separate CPU cluster.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Halo finding is usually done after a simulation has finished, by reading back every saved snapshot. At exascale this reading is the bottleneck, and most snapshots are never analysed. In-situ halo finding moves the work into the simulation, so each halo catalog is made as the run passes the output time.

The finder must share the GPUs and memory with the gravity and gas solvers, and it must not slow the run much. It must also see all the particles in each halo, which can cross the boundaries between nodes.

The ask: an in-situ halo finder that matches an offline reference, adds only a few percent to the run time on 1024 GPUs, and writes catalogs that are a tiny fraction of the particle output.

## Why it matters

Groups studying how halos change over time need catalogs at many steps. On day one, a team would run a large box with in-situ halo finding and get catalogs at every output they need, without storing the full particles.

## The benchmark

Status: **needed**.

The reference is an offline finder run on the same snapshots, on a separate CPU cluster. Test runs use seeds chosen after the finder is frozen. The harness reports the mass function difference above 10¹² solar masses, the run time added by the finder on 1024 GPUs, and the size of each catalog relative to the particle output.

## What exists today

Some large projects have used in-situ analysis for simple statistics and for catalogs at a few outputs. Full in-situ halo finding at large scales is rare, and its overhead is reported for few systems. Offline finders remain the standard, and the cost of reading back data is accepted by most groups.

## Where to start

Add an in-situ halo finder to a small run on a few GPUs, and compare its catalog with an offline reference at each output. Measure the overhead relative to the simulation step. Scale to more GPUs and check that the halo spanning across nodes is handled correctly. Measure the catalog size per output, and compare it with the particle output size.

## What counts

A solution meets the target when the mass function, overhead and catalog size lines are all met at 1024 GPUs. Partial credit goes to a finder that meets the mass function line on a small run, or one that meets the overhead line without the full mass range.
