---
id: particle-unbinding-halo-membership
title: Exact particle unbinding for halo membership
short: A method that checks each particle in a halo to see whether it is really bound there, instead of assigning it by distance alone.
field: cosmology
tags:
- halo-finder
- unbinding
- membership
- dark-matter
- subhalos
difficulty: 29
benchmark: needed
status: open
reviewed: false
unlocks: Halo masses and profiles would be free of stray particles, which would sharpen tests of halo models and of the mass function.
target:
- metric: Fraction of particles bound to each halo vs a reference energy calculation for the same halos, measured on one 64-core CPU node
  goal: ≥ 99%
- metric: Halo mass function above 10¹² solar masses vs a reference code on the same snapshot
  goal: ≤ 1% difference
- metric: Time to unbind all halos in a 1024³-particle snapshot, one 64-core CPU node
  goal: ≤ 30 min
compute: A CPU node for each snapshot. Reference energy calculations are the main cost for large halos.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A halo finder decides which particles belong to a halo. Distance alone is a poor guide, since a particle can be close to a halo and still be moving too fast to stay in it. Particles that are not bound pull the mass estimate up and blur the halo profile.

Unbinding removes particles whose energy is too high to be bound. It is done iteratively, because removing particles changes the potential of the rest. The energy must be computed with the particles in the halo and the potential of the halo's neighbours, which can be expensive for large halos.

The ask: an unbinding method that agrees with a reference energy calculation on bound particles, gives a stable halo mass function, and runs on a CPU node for a 1024³-particle snapshot in about half an hour.

## Why it matters

Halo mass functions and profiles are sensitive to unbound particles. On day one, a team would run the unbinding step on a set of snapshots and compare their halo masses with a reference catalog.

## The benchmark

Status: **needed**.

The reference is an exact energy calculation for each halo, run on a 64-core CPU node, on snapshots that were not used to set the method. Test snapshots come from held-out simulations, with seeds chosen after the method is frozen. The harness reports the bound fraction, the mass function difference above 10¹² solar masses against a published reference code, and the time to unbind a 1024³-particle snapshot.

## What exists today

Unbinding is used in several halo finders, and some use approximate potentials to save time. Exact calculations are costly for large halos, so most finders accept a small error. The effect of the approximation on the halo mass function is reported for a few snapshots only, and the cost at large halo mass is not always stated.

## Where to start

Take a snapshot and compute the exact energy for particles in a few halos, using a direct sum. Compare the result with the approximate potential used in a standard finder. Find which halos have the largest difference, and test an approximate potential that matches the exact one there. Run the iteration on all halos, and measure the mass function difference and the time on one node.

## What counts

A solution meets the target when the bound fraction, mass function and time lines are all met. Partial credit goes to a method that meets the bound fraction line for halos above a set mass, or one that meets the mass function line with a longer run time.
