---
id: relativistic-light-cone-effects-galaxy-mocks
title: Relativistic light-cone effects in fast galaxy mocks
short: A way to add the effects of light travel, such as lensing magnification and Doppler shifts, to fast galaxy mocks, so that they match the observed sky.
field: cosmology
tags:
- light-cone
- relativistic-effects
- magnification
- redshift-space
- mocks
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Tests of large-scale clustering at the largest scales, where these effects are biggest, could use mocks that include them, instead of ignoring them.
target:
- metric: Galaxy number counts and two-point correlation function on scales above 100 Mpc/h, max relative difference against a full general-relativistic ray-traced reference, 10 light cones
  goal: ≤ 2%
- metric: Wall time to apply the effects to a light cone of 10⁸ galaxies, one 64-core CPU node
  goal: ≤ 15 min
- metric: Recovered magnification bias, max relative difference in the number counts slope against the reference, 10 light cones, one 64-core CPU node
  goal: ≤ 5%
compute: CPU work with a full ray-traced reference for training and tests. A few months of work for a strong team.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A galaxy seen in the sky does not sit exactly where its redshift says. The redshift includes the expansion and the galaxy's own motion, while the light path bends and the galaxy's apparent brightness is changed by lensing. These relativistic effects are small at most scales, but they grow with distance and matter most for the largest-scale clustering and for magnitude-limited counts.

Full ray tracing through a light cone includes all of these effects, but it is costly to run for many mocks. Simple mocks usually use the flat-sky, redshift-space approximation, which leaves out parts of the effect.

The problem asks for a method that adds the relativistic light-cone effects to a fast mock, matches the full ray-traced reference on large scales and in the magnification bias, and runs in a fraction of the time of the reference.

## Why it matters

Survey teams testing large-scale clustering and magnitude-limited samples would use it on day one. Without these effects, a mock can show an apparent signal on the largest scales that is not in the sky.

## The benchmark

Status: **needed**.

Reference counts and clustering come from a full general-relativistic ray-traced light cone for 10 realizations, with setup fixed before freezing. A held-out set of realizations is chosen by the benchmark keepers after freezing, with different magnitude limits. The harness compares number counts, the correlation function above 100 Mpc/h, and the magnification bias. Timing is measured on one 64-core CPU node for 10⁸ galaxies.

## What exists today

Full ray-traced light cones are available in research codes, and most survey studies use the redshift-space approximation for mocks. Analytic and perturbative treatments of the magnification bias and the large-scale effects exist, and they are accurate at linear order. A fast way to add the full set of effects to a mock, with a checked error on the largest scales, is not yet standard.

## Where to start

Start with the magnification and the Doppler terms in a single light cone, and compare the counts against the full ray-traced reference. Add the gravitational redshift and the light-cone geometry in turn. Measure the correlation function above 100 Mpc/h at each step. Test the magnification bias with several magnitude limits on the held-out set.

## What counts

Meets the target if all three lines pass on the held-out realizations. Partial credit for the counts and clustering matched with the magnification bias missed, or for the effects added at linear order only.
