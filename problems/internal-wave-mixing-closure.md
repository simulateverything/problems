---
id: internal-wave-mixing-closure
title: Mixing in the deep ocean from internal waves
short: A rule for how internal waves in the ocean interior stir heat and carbon into the deep sea, which is weakly known and hard to measure.
field: climate
tags:
- internal waves
- diapycnal mixing
- deep ocean
- parameterization
- ocean circulation
difficulty: 58
benchmark: needed
status: open
reviewed: false
unlocks: Ocean models could place the deep mixing that sets the overturning circulation, which controls how long heat and carbon stay in the deep sea.
target:
- metric: Diapycnal diffusivity against microstructure observations on hidden transects (relative error of the regional mean)
  goal: ≤ 30 %
- metric: Meridional overturning in a coarse global run, against the reference run with resolved mixing (difference)
  goal: ≤ 2 Sv
- metric: Cost per column, one 64-core CPU node, compared with the standard closure
  goal: ≤ 1.1 times the standard cost
compute: Small for fitting to published observations. Coarse global tests need a few CPU-weeks.
starting_points:
- name: NEMO
  url: https://www.nemo-ocean.eu
  note: An ocean model where internal wave mixing closures are implemented and can be tested.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Waves on the density layers inside the ocean break and mix the water. This mixing is weak, about a few thousandths of a metre squared per second in the deep sea, but it is spread across the whole ocean. It lifts cold deep water back to the surface, which sets how the overturning circulation works.

Ocean models cannot see these waves. They use a constant mixing or a closure based on the wave field, which is poorly constrained. Small changes in the mixing change the overturning and the heat stored in the deep sea over centuries.

This problem asks for a closure for internal wave mixing that depends on the local ocean state. It should match microstructure observations on hidden transects and give a stable overturning in a coarse global run.

## Why it matters

Ocean and climate modellers would use it on day one to set the deep mixing in their models. It controls how much heat the deep ocean takes up and how long it holds carbon.

## The benchmark

Status: **needed**.

The reference is published microstructure measurements of mixing across several ocean regions, and a reference coarse global run with its overturning. Some transects are held back: the benchmark keepers keep a hidden set of regions and generate the reference run after the closure is frozen. The harness reports the regional mixing error on the hidden transects, the overturning difference and the cost on one 64-core CPU node.

## What exists today

Internal wave mixing is included in many ocean models through closures based on the wave field or on the energy available. The closures give mixing that is roughly correct on average, but they differ in the spatial pattern and in the regions with strong topography. Observations are sparse, and the overturning is sensitive to the choice.

## Where to start

Collect the published microstructure data and build a regional mean of the diffusivity. Compare existing closures on the same regions and find the largest mismatches. Fit a closure that depends on the stratification, the strain and the bottom slope. Test the closure in a coarse global run and check that the overturning remains stable over several centuries of model time.

## What counts

Meets the target if all three lines pass on hidden transects and the global run. Partial credit for a closure that passes the mixing line on one ocean basin, or one that gives a stable overturning but misses the regional pattern.
