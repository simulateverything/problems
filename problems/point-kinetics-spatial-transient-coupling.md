---
id: point-kinetics-spatial-transient-coupling
title: Spatial neutron kinetics for reactivity insertion transients
short: A fast method that tracks how neutron power changes across a reactor core during a fast transient, such as a control rod moving out.
field: nuclear
tags:
- reactor-kinetics
- transients
- neutronics
- spatial-kinetics
- safety
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Safety analysts could see where the power peaks during a transient, rather than only how the total power rises, and check fuel limits at that point.
target:
- metric: Peak power and its location vs a reference transient calculation on 8 fresh benchmark transients, mean relative error in peak power
  goal: ≤ 3 %
- metric: Total power history vs the reference over the simulated transient, mean relative error
  goal: ≤ 2 %
- metric: Wall time for one 10-second transient on a three-dimensional core model, one 64-core CPU node
  goal: ≤ 5 min
- metric: 'Licence: OSI-approved, builds from source'
  goal: pass
compute: A time-dependent neutron diffusion or transport solve on a three-dimensional mesh, with many time steps. Minutes to an hour per transient.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A reactivity insertion transient happens when a control rod is withdrawn, or some other change adds reactivity quickly. The neutron power can then rise sharply, and it matters where in the core the rise happens. Point kinetics treats the core as one block, which is fast but misses the peak. Full spatial kinetics solves the flux in three dimensions, which is slower. The ask is an open method that gives a good spatial estimate for transients at a cost that makes many cases practical. It must match a reference transient calculation for fresh cases, including the location of the peak.

## Why it matters

Reactor safety teams check that a fast reactivity insertion keeps the fuel within its limits. On day one, a team runs a set of rod ejection cases and reads the peak power and its location for each.

## The benchmark

Status: **needed**.

Reference values come from a published reference transient calculation on eight fresh benchmark transients, generated after the method is frozen. Benchmark keepers hold back these transients as a blind set, and the author does not see their reference results. The harness compares peak power, peak location and the total power history, and times one transient on one 64-core CPU node.

## What exists today

Spatial kinetics codes are used in reactor safety analysis, with several methods in use, including nodal and quasi-static approaches. They are accurate for typical transients, and their cost limits how many cases a team can run. Open methods with documented accuracy for peak location are less common.

## Where to start

Set up a two-dimensional quasi-static method for a single rod ejection and compare with the reference peak power. Then extend to three dimensions with a coarse mesh and a reactivity feedback model. Test the peak location on two fresh cases before running the blind set.

## What counts

Meeting the target means passing all four lines on the blind transients. Partial credit goes to a method that matches the reference peak power within 5 % for a two-dimensional rod ejection.
