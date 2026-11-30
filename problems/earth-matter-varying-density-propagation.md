---
id: earth-matter-varying-density-propagation
title: Neutrino propagation through the varying density of the Earth
short: Long-baseline neutrinos pass through the Earth, where the density changes with depth, and this tool calculates how their flavour changes along the way.
field: particle
tags:
- earth matter effect
- neutrino propagation
- long baseline
- density profile
- oscillation
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Atmospheric and long-baseline analyses could use exact propagation through the Earth's density profile, which removes an approximation that limits the mass ordering measurement.
target:
- metric: Maximum difference in the flavour transition probability from a high-precision reference propagation, over 10⁴ fresh energy, zenith and mixing-parameter points
  goal: ≤ 10⁻³
- metric: Wall time for 10⁴ paths through the Earth at a range of zenith angles, one 64-core CPU node
  goal: ≤ 10 s
- metric: Wall time for the same paths on one H100 GPU
  goal: ≤ 1 s
compute: A GPU workstation and a model of the Earth's density profile. An attempt is a few months of engineering and testing.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Neutrinos from the atmosphere or from a long-baseline beam can travel through the Earth before they reach a detector. As they pass through, the electrons in the rock change the oscillation, and the change depends on the density along the path. The Earth's density increases from the crust to the core, and the path depends on the zenith angle.

The propagation is solved by evolving the flavour state through many thin layers of constant density. This is accurate, but it is slow when many paths and energies are needed, which is the case for a full analysis. Simple approximations are faster, but they lose accuracy in some energy and angle regions, which matters for the mass ordering.

The task is to build a fast propagation method through the Earth's density profile that agrees with a high-precision reference at the level needed for the mass ordering.

## Why it matters

Atmospheric and long-baseline analysts use this propagation for every event. On day one, a group could replace its approximation with the new propagation and compare the predicted event rates with the reference.

## The benchmark

Status: **needed**.

The reference is a high-precision layered propagation through the same density profile, run on fresh energy, zenith and mixing-parameter points drawn after the method is frozen. The harness reports the largest difference in the transition probability against the reference, and times the propagation on one 64-core CPU node and one H100 GPU.

## What exists today

The layered propagation is the standard reference and is implemented in public codes. Analytic approximations are used in many analyses, and they are accurate in some regions of energy and angle, but less accurate near the resonance. A fast method that is accurate across the full region, checked against the layered reference, is not yet established in open software.

## Where to start

Implement the layered propagation with a simple density profile, and check it against the reference code. Then use the full Earth model, and find the energy and angle regions where a common approximation fails. Build a faster method that uses fewer layers near the resonance, and check its difference from the reference. Test on points drawn after the method is frozen, and time the batched version.

## What counts

A solution meets the target if its transition probabilities agree with the reference within 10⁻³ and it meets the timing goals. Partial credit is given for a method that meets the accuracy goal away from the resonance, with the resonance region reported.
