---
id: merger-tree-stable-across-snapshots
title: Stable merger trees for exascale snapshot series
short: A way to link halos from one saved snapshot to the next across a whole simulation, so each halo keeps one history even when the output is huge.
field: cosmology
tags:
- merger-trees
- halo-history
- exascale
- snapshots
- catalogs
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: Galaxy formation models could draw on full halo histories from very large simulations, which would connect small and large scales.
target:
- metric: Fraction of halos above 10¹² solar masses with one unbroken main branch vs a reference tree builder on the same snapshots
  goal: ≥ 98%
- metric: Mass accretion history of main branch halos vs a reference tree builder, at redshifts from 0 to 5
  goal: ≤ 5% difference
- metric: Time to build trees for 100 snapshots of a 2048³-particle run, one node with 8 H100 GPUs
  goal: ≤ 6 h
compute: A multi-GPU node for the tree build. The reference tree builder runs on a CPU cluster for comparison.
starting_points:
- name: AbacusSummit
  url: https://abacussummit.readthedocs.io
  note: Public documentation for very large simulation outputs with halo catalogs, a realistic test case for trees.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A merger tree links each halo at one time to its progenitors at earlier times. Halos merge and split between saved snapshots, and each link must be right. A wrong link breaks the history of a halo and can make a galaxy look as though it formed from the wrong material.

Matching halos across snapshots uses shared particles, positions and masses. Most methods work well for isolated halos, but at very large outputs there are many more halos, and the snapshots are spaced far apart. The matching must hold when a halo is hard to find in one snapshot and easy to find in the next.

The ask: a merger tree builder that links halos across 100 snapshots of a 2048³-particle run, keeps main branches unbroken for most massive halos, and finishes in a few hours on one eight-GPU node.

## Why it matters

Galaxy formation and halo assembly studies depend on halo histories. On day one, a team would build trees for a full run and use the main branches to compute the accretion history of a set of clusters.

## The benchmark

Status: **needed**.

The reference is a validated tree builder run on the same snapshots on a CPU cluster. Test snapshots come from held-out runs with seeds chosen after the builder is frozen. The harness reports the unbroken main branch fraction above 10¹² solar masses, the accretion history difference at redshifts 0 to 5, and the time for 100 snapshots on one node with 8 H100 GPUs.

## What exists today

Merger tree builders are used in most large projects and are well tested on standard runs. Their results can differ in how they handle mergers and split halos. Exascale outputs with many snapshots are rarely processed in full, and the stability of the trees over that many outputs is not widely reported.

## Where to start

Take a set of snapshots from a validated run and build trees with the reference builder. Write a matching step on the GPU using shared particles, and compare the main branches for a few halos. Check the links where the halo is hard to find and where mergers happen. Scale to 100 snapshots and measure the total time, then test the main branch fraction on held-out seeds.

## What counts

A solution meets the target when the main branch, accretion history and time lines are all met. Partial credit goes to a builder that meets the main branch line for halos above a higher mass, or one that meets the accretion line on a smaller set of snapshots.
