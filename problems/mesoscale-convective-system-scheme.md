---
id: mesoscale-convective-system-scheme
title: A parameterization for organised storm systems
short: A scheme for large clusters of thunderstorms that last for hours, which carry much of the rain in the tropics and mid-latitudes.
field: climate
tags:
- mesoscale convective systems
- organisation
- parameterization
- stratiform rain
- convection
difficulty: 80
benchmark: needed
status: open
reviewed: false
unlocks: Coarse models could represent the wide, long-lived rain areas that a single-cloud scheme cannot.
target:
- metric: Stratiform rain area and lifetime of simulated systems, against convection-permitting reference runs on hidden cases (relative error)
  goal: ≤ 25 %
- metric: Rain totals over a 30-day tropical test, against the reference (relative error)
  goal: ≤ 15 %
- metric: Cost per column compared with the standard convection scheme, one 64-core CPU node
  goal: ≤ 2 times the standard cost
compute: Weeks of storm-resolving runs for the reference. Testing a scheme in a global model needs a few CPU-weeks.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many storms do not stay single cells. They join into long-lived systems tens to hundreds of kilometres across. These mesoscale convective systems have a core of heavy rain and a wide region of lighter stratiform rain behind it. They carry much of the rain in the tropics and in summer storms at mid-latitudes.

A scheme that treats each cloud on its own misses this structure. The cold pools from one storm trigger the next, and the anvil of ice cloud spreads out and changes the heating. Coarse models get the total rain roughly right, but its distribution and timing are often poor.

This problem asks for a scheme that represents organised storm systems, with a rain core, a stratiform region and the feedback from cold pools. It should match storm-resolving reference runs and run within a small multiple of the standard cost.

## Why it matters

Tropical meteorologists and climate modellers would use it on day one to get the wet season and the rainfall patterns right. It would also improve the link between convection and large-scale circulation, such as the Madden-Julian oscillation.

## The benchmark

Status: **needed**.

The reference is storm-resolving simulations of tropical and mid-latitude cases with organised convection. The benchmark keepers hold back a hidden set of cases, generated after the scheme is frozen. The harness reports the stratiform area and lifetime errors, the 30-day rain total error in a tropical test and the cost per column on one 64-core CPU node.

## What exists today

Some climate models include a simple representation of organised convection, often through a cold-pool or a memory term. These help with the timing of rain but are tuned to specific regions. Storm-resolving models capture organisation directly but are too costly for climate runs. The stratiform part of the rain is rarely right.

## Where to start

Measure the stratiform fraction and the system lifetime in storm-resolving runs. Start with a simple two-part scheme, a convective core and a stratiform anvil that decays with time. Add a cold-pool term that triggers new convection downwind, and test each piece alone. Keep the state variables few, so that the scheme stays cheap.

## What counts

Meets the target if all three lines pass on hidden cases. Partial credit for a scheme that gets the stratiform area right but not the lifetime, or one that matches rain totals in the tropics but not in mid-latitudes.
