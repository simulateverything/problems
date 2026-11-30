---
id: orphan-galaxy-tracking-subhalo-catalogs
title: Orphan galaxies kept in subhalo catalogs
short: A rule for keeping galaxies whose dark matter halo has been lost to stripping, so their stars still count in the galaxy population.
field: cosmology
tags:
- orphan-galaxies
- subhalos
- galaxy-assignment
- catalogs
- satellites
difficulty: 52
benchmark: needed
status: open
reviewed: false
unlocks: Satellite populations in mock catalogs would no longer lose their galaxies too early, which matters for cluster galaxy counts.
target:
- metric: Number of satellite galaxies in halos above 10¹⁴ solar masses vs a published cluster galaxy count
  goal: within 10%
- metric: Clustering of satellites at separations below 1 Mpc vs a published survey measurement, measured on one 64-core CPU node
  goal: ≤ 10% difference
- metric: Time to track orphan galaxies in a 1024³-particle catalog, one 64-core CPU node
  goal: ≤ 20 min
compute: A CPU node for each catalog. The survey comparisons are small by comparison.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When a satellite halo is stripped below the finder's limit, its galaxy often remains, but it has no halo to sit in. Such galaxies are called orphans. Simple catalogs drop them, which removes many satellites from clusters. Others freeze the galaxy at the position of the last halo, which makes it look too bright or too clustered.

Tracking an orphan means following its last known position and velocity, and updating it with the host's motion. The rule decides when a galaxy is lost, how long it survives, and whether it can merge with the centre. Each choice changes the satellite counts and their clustering.

The ask: an orphan rule that keeps satellite counts in clusters and their clustering at small scales close to published measurements, at low cost per catalog.

## Why it matters

Mock catalogs for cluster surveys depend on the satellite population. On day one, a team would build a catalog with orphan tracking and compare the cluster galaxy counts with published measurements.

## The benchmark

Status: **needed**.

The targets come from published cluster galaxy counts and from a published survey clustering measurement. Test catalogs come from simulations with seeds held out and chosen after the rule is frozen. The harness reports the satellite count difference in halos above 10¹⁴ solar masses, the satellite clustering difference below 1 Mpc, and the tracking time on one 64-core CPU node.

## What exists today

Orphan treatments appear in several mock catalog codes. Some drop orphans at the stripping limit, while others keep them with a fixed survival time. Comparisons with cluster counts are made for a few clusters. The effect on small-scale clustering is often shown only in part, and the rules are rarely tested on held-out simulations.

## Where to start

Build a catalog with a standard finder and count the satellites lost at the stripping limit. Compare the satellite counts in massive halos with a published measurement. Add an orphan rule that keeps each lost galaxy for a set time, and measure the counts and clustering again. Tune the survival time on one set of simulations and test on held-out ones. Measure the tracking time on one node.

## What counts

A solution meets the target when the satellite count, clustering and time lines are all met. Partial credit goes to a rule that meets the count line in one cluster mass bin, or one that meets the clustering line on a smaller catalog.
