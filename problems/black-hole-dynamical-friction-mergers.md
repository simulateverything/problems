---
id: black-hole-dynamical-friction-mergers
title: Black hole dynamical friction and mergers in subgrid models
short: A model for how black holes sink to the centre of a galaxy and merge, which is too small to see in a box and so must be treated as a rule.
field: cosmology
tags:
- black-holes
- mergers
- dynamical-friction
- subgrid
- gravitational-waves
difficulty: 52
benchmark: needed
status: open
reviewed: false
unlocks: Black hole merger rates from simulations could be compared with gravitational wave catalogs on equal terms.
target:
- metric: Black hole merger rate per unit volume vs a high-resolution reference that resolves the orbit of each black hole in one halo
  goal: within 0.5 dex
- metric: Fraction of black holes that reach the galaxy centre within 1 Gyr after a merger, vs the same reference
  goal: ≤ 10 percentage points difference
- metric: Overhead of the merger step relative to the gravity step, one 64-core CPU node
  goal: ≤ 5%
compute: A CPU cluster for the box runs and a set of high-resolution orbit tests.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When two galaxies merge, their black holes sink to the centre by dynamical friction. The friction comes from stars and gas that the black holes pull on as they move. In a box, the black holes are too small to resolve, so each one is a particle that is either held in place or moved by a rule.

The rule decides how fast the black holes sink, and whether they merge. Choices that are too fast merge black holes that would not join in reality. Choices that are too slow leave them wandering. Both change the mass and the accretion of the central black hole.

The ask: a sub-grid rule for dynamical friction and mergers that matches a high-resolution orbit reference, and gives a merger rate that agrees with the reference within a set tolerance.

## Why it matters

Gravitational wave studies need merger rates from models, and the rules here set them. On day one, a team would use this rule to predict the merger rate in a box and compare with the rate from a separate model.

## The benchmark

Status: **needed**.

The reference is a high-resolution simulation that resolves each black hole's orbit within one halo, using seeds chosen after the rule is frozen. The harness reports the merger rate error per unit volume, the fraction of black holes that reach the centre within 1 Gyr, and the overhead of the merger step on one 64-core CPU node.

## What exists today

Dynamical friction rules are used in many simulations, and their merger rates are compared with a few reference runs. The rules are often simple, and their effect on the central black hole mass is shown in a limited number of cases. Merger rates from different models disagree by large factors, and the reasons are not always clear.

## Where to start

Set up a high-resolution merger in one halo and measure how each black hole's orbit decays. Compare this with a simple friction rule in the same halo, and find the parameter that matches the decay time. Test the rule on several halos with different masses. Then run a box and measure the merger rate against the reference. Record where the rule fails, such as in gas-poor mergers.

## What counts

A solution meets the target when the merger rate, central fraction and overhead lines are all met. Partial credit goes to a rule that meets the merger rate line for equal-mass mergers, or one that meets the central fraction line in one halo.
