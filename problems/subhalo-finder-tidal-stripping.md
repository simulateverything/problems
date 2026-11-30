---
id: subhalo-finder-tidal-stripping
title: A subhalo finder that tracks tidal stripping
short: A subhalo finder that keeps following a satellite halo after its outer parts are pulled off by a larger halo, so the satellite is not lost from the catalog.
field: cosmology
tags:
- subhalos
- tidal-stripping
- halo-finder
- satellites
- catalogs
difficulty: 48
benchmark: needed
status: open
reviewed: false
unlocks: Satellite galaxies would stay in catalogs for their full history, which would make the number of satellites in clusters right.
target:
- metric: Number of subhalos above 10¹⁰ solar masses within host halos vs a high-resolution reference, measured on one 64-core CPU node
  goal: ≤ 5% difference
- metric: Subhalo mass at infall, recovered vs the reference, for subhalos that are stripped by more than 90%
  goal: ≤ 0.3 dex
- metric: Time to find subhalos in a 1024³-particle snapshot, one 64-core CPU node
  goal: ≤ 1 h
compute: A CPU node for each snapshot. High-resolution reference runs are the main cost.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A satellite halo falling into a larger one loses its outer parts to tides. Its mass drops, and a simple finder may stop seeing it as a separate object. Once it is lost, it cannot be followed back to its infall mass, which is the mass that galaxy models often use.

Tracking stripped subhalos needs a finder that keeps a record of their particles and of their centre, and that can tell a stripped satellite from a smooth part of the host. Errors come from both sides: keeping too many spurious subhalos, or dropping real ones too early.

The ask: a subhalo finder that keeps stripped satellites in the catalog, recovers their infall mass, and matches a high-resolution reference count of subhalos in host halos.

## Why it matters

Satellite galaxies in clusters depend on their infall history, and that history depends on how the subhalo finder tracks stripping. On day one, a team would run the finder on a cluster box and use the catalog for a satellite study.

## The benchmark

Status: **needed**.

The reference is a high-resolution simulation with the same initial conditions, where subhalos are resolved well. Test snapshots come from held-out simulations with seeds chosen after the finder is frozen. The harness reports the subhalo count difference above 10¹⁰ solar masses, the infall mass error for heavily stripped subhalos, and the finding time on one 64-core CPU node.

## What exists today

Several subhalo finders track satellites through stripping, using particle tags or a tree of positions. Their counts agree with high-resolution runs in many tests, though heavily stripped satellites are the hardest case. Infall masses are recovered with uncertainties that depend on the finder, and this is not always stated in catalogs.

## Where to start

Take a high-resolution cluster snapshot and find the subhalos with a standard finder. Check the counts against the reference, and identify the satellites that are lost during stripping. Add a rule that keeps each lost satellite by its particle tags, and test whether its infall mass is recovered. Tune the rule on one set of snapshots and check it on held-out ones, then time the finder on a full snapshot.

## What counts

A solution meets the target when the count, infall mass and time lines are all met. Partial credit goes to a finder that meets the count line for one host halo mass, or one that meets the infall mass line for satellites that are only partly stripped.
