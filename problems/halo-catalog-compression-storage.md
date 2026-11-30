---
id: halo-catalog-compression-storage
title: Compact halo catalogs that keep the statistics
short: A way to store halo catalogs in a fraction of the space, with the halo masses and positions still good enough for the usual statistics.
field: cosmology
tags:
- halo-catalogs
- compression
- storage
- data-reduction
- simulation-output
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Large simulation suites could keep many more catalogs on disk, which would make reanalysis practical for more groups.
target:
- metric: Halo mass function from compressed catalogs vs the full catalog, mass range above 10¹² solar masses, measured on one 64-core CPU node
  goal: ≤ 0.1% difference
- metric: Two-point clustering of halos from compressed catalogs vs the full catalog, separations above 5 Mpc
  goal: ≤ 0.5% difference
- metric: Storage size of a catalog for 10⁸ halos relative to the original format
  goal: ≤ 25%
compute: A CPU node for the compression and checks. The cost is small compared with the simulations that produce the catalogs.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A simulation can produce billions of halos across its outputs. Each halo has a position, velocity, mass and several derived properties. Storing all of them for every snapshot takes a great deal of space, and many groups keep only a few outputs.

Compression can reduce the size, for example by storing fewer digits or by sharing structure between related halos. The question is which properties are safe to reduce. Small errors in positions can change clustering on small scales, and small errors in masses can shift the mass function in the tail.

The ask: a catalog format that cuts storage to a quarter of the original, keeps the halo mass function and clustering within set tolerances, and can be read by standard tools.

## Why it matters

Teams that run large suites need to revisit their catalogs years later. On day one, a group would re-measure the mass function and clustering from a compressed suite and find the statistics they need still hold.

## The benchmark

Status: **needed**.

The reference is the full, uncompressed catalog from the same simulation. Test catalogs come from simulations with seeds held out and chosen after the format is frozen. The harness reports the mass function difference, the clustering difference at separations above 5 Mpc, and the storage size for 10⁸ halos, all on one 64-core CPU node.

## What exists today

Standard formats store halo catalogs in binary tables with full precision. Some projects have reduced precision or dropped properties to save space, and the effect on statistics is reported in a few cases. A common standard for compressed catalogs does not exist, and the tests of the statistics are not always published.

## Where to start

Take a full catalog from one simulation and measure its mass function and clustering. Reduce the precision of the positions and masses step by step, and find where the statistics first change beyond the tolerance. Remove derived properties that can be recomputed, and record the size saved at each step. Check the result on a second simulation with held-out seeds, and confirm that it reads with a standard tool.

## What counts

A solution meets the target when the mass function, clustering and storage lines are all met. Partial credit goes to a format that meets the mass function and storage lines but not clustering, or one that meets the clustering line at a larger storage size.
