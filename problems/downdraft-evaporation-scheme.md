---
id: downdraft-evaporation-scheme
title: How rain-cooled downdrafts spread from storms
short: A scheme for the cold, sinking air that forms as rain evaporates under a storm, which spreads out and triggers new storms.
field: climate
tags:
- downdrafts
- evaporation
- cold pools
- convection
- parameterization
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Models would show when storms die out and when they spread, which changes rain totals over land.
target:
- metric: Downdraft mass flux and cold pool depth, against storm-resolving reference profiles on hidden cases (relative error)
  goal: ≤ 20 %
- metric: Surface cooling under a storm, against the reference (RMS error)
  goal: ≤ 1 K
- metric: Cost per column, one 64-core CPU node
  goal: ≤ 1.1 times the standard cost
compute: Weeks of work with a few GPU-days for the reference runs.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When rain falls through dry air under a storm, it evaporates. The evaporation cools the air, which then sinks as a downdraft. When the cold air hits the ground, it spreads out as a cold pool. The edge of the cold pool can lift new air and trigger the next storm, so the process controls how storms move and how long they last.

Most convection schemes handle downdrafts with a simple rule. The rule depends on the rain rate and the dryness of the air below the cloud. It often gives too little cooling or too little spreading. The error shows up as storms that die too early or do not spread far enough.

This problem asks for a downdraft scheme that matches storm-resolving cold pools across different dry layers and rain rates, and that costs little extra in a column model.

## Why it matters

Regional modellers and forecasters would use it on day one to get the strength and timing of storm outflows. Better cold pools help them forecast gusts and the next round of storms.

## The benchmark

Status: **needed**.

The reference is storm-resolving simulations of single and repeated storms over several dry-air profiles and rain rates. The benchmark keepers hold back a hidden set of profiles, generated after the scheme is frozen. The harness reports the mass flux and cold pool depth errors on the hidden set, the surface cooling error and the cost on one 64-core CPU node.

## What exists today

Most convection schemes use a simple downdraft model driven by rain evaporation, and it works for typical storms. Storm-resolving runs show that cold pools depend on the depth and dryness of the sub-cloud layer, and simple rules miss this. The effect of cold pools on storm organisation is not well captured in coarse models.

## Where to start

Measure the evaporation and cooling in a set of storm-resolving runs with different dry layers. Fit a downdraft mass flux as a function of rain rate and sub-cloud dryness. Check the energy budget of the cold pool at every step. Test the scheme in a single column first, then in a regional run with repeated storms.

## What counts

Meets the target if all three lines pass on hidden profiles. Partial credit for a scheme that passes the surface cooling line alone, or one that is right for dry sub-cloud layers but not for moist ones.
