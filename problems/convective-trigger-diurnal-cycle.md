---
id: convective-trigger-diurnal-cycle
title: Getting the daily timing of storms right
short: A fix to the rule that decides when convection starts, so that storms over land peak in the afternoon as they do in nature.
field: climate
tags:
- diurnal cycle
- convective trigger
- land surface
- convection
- climate models
difficulty: 66
benchmark: needed
status: open
reviewed: false
unlocks: Models would show the right timing of afternoon storms, which matters for rain totals and for the heat that land stores at night.
target:
- metric: Daily phase error of the rain peak over land, against observed diurnal composites (absolute error)
  goal: Within one hour
- metric: Amplitude of the daily rainfall cycle over land, against observed composites (relative error)
  goal: ≤ 20 %
- metric: Wall time for a 10-year global run on one 64-core CPU node, against the standard scheme
  goal: ≤ 1.1 times the standard time
compute: A few CPU-weeks for global tests. Diagnostic work needs only a laptop.
starting_points:
- name: CESM
  url: https://github.com/ESCOMP/CESM
  note: A climate model where the convective trigger can be changed and tested globally.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Over land, sunlight warms the surface during the day. Warm air rises and storms form, usually in the afternoon. Many climate models get this timing wrong. They often make rain too early in the day or too weakly, and the error is a long-standing one in the models.

The cause sits partly in the trigger, the rule that says when a column is allowed to start convection. Triggers respond to the surface and the air above it in ways that are hard to match to observations. Changing one part of the rule often breaks another part.

This problem asks for a convective trigger that puts the afternoon peak of rain over land at the right time and keeps the amplitude of the daily cycle close to observed values, without raising the model's cost.

## Why it matters

Climate and weather modellers use the daily cycle as a test of their convection. Getting it right also affects heat exchange between land and air, and so near-surface temperatures and heat extremes.

## The benchmark

Status: **needed**.

The reference is gridded observed composites of the daily rainfall cycle over land regions, along with the model's own standard runs. The benchmark keepers hold back a hidden set of regions and seasons, and the trigger is frozen before they run. The harness reports the peak timing error and the amplitude error over the hidden regions, and the global run time on one 64-core CPU node.

## What exists today

Most climate models produce rain over land too early in the day, or too evenly across it. Several fixes have been proposed, including changes to the trigger and to the entrainment rate, but each tends to improve one aspect and worsen another. The problem is still open in most models.

## Where to start

Diagnose the bias first: compare the timing of convective onset and rainfall peak in one model over several regions. Identify which trigger input, such as the boundary-layer depth or the convective inhibition, leads the error. Make a single change at a time and test it globally. Check that the change does not shift the mean rainfall of the model too far.

## What counts

Meets the target if all three lines pass on hidden regions and seasons. Partial credit for a trigger that fixes the timing but not the amplitude, or one that passes the timing line over a single region.
