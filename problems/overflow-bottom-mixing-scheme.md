---
id: overflow-bottom-mixing-scheme
title: Mixing where dense water spills down slopes
short: A scheme for the mixing that happens when cold, dense water spills down the sides of ocean basins, a process too small for coarse models to see.
field: climate
tags:
- overflows
- bottom boundary layer
- dense water
- mixing
- ocean models
difficulty: 65
benchmark: needed
status: open
reviewed: false
unlocks: Ocean models could get the properties of deep water formed at high latitudes right, which sets the deep ocean's temperature and salt.
target:
- metric: Dilution of an overflow plume over a slope, against high-resolution simulations on hidden cases (relative error of the transport)
  goal: ≤ 20 %
- metric: Properties of the deep water mass in a coarse global run, against observations (RMS error in temperature)
  goal: ≤ 0.3 K
- metric: Cost per model grid column, one 64-core CPU node, compared with the standard scheme
  goal: ≤ 1.2 times the standard cost
compute: A few GPU-weeks for high-resolution overflow simulations. Global tests need a few CPU-weeks.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In a few places, such as the Nordic Seas and the Antarctic shelf, very cold and salty water is formed at the surface. It is dense enough to sink, and it flows down the slopes of the ocean basins as an overflow. The plume entrains water from above as it goes. The mixing sets the properties of the deep water that fills the basins.

Coarse ocean models cannot resolve the overflow. Their grid is too wide for the plume, so the mixing is either too weak or placed in the wrong layer. The result is deep water that is too warm, too fresh or too light, and a wrong overturning.

This problem asks for a scheme that represents the dilution of overflows in coarse models. It should match high-resolution plume dilution on hidden cases and give realistic deep water properties in a global run.

## Why it matters

Ocean and climate modellers would use it on day one to set the deep water in their models. The deep water sets how the ocean holds heat and carbon over centuries.

## The benchmark

Status: **needed**.

The reference is high-resolution simulations of overflow plumes over several slope shapes and rotation rates, plus observed deep water temperature and salinity. A hidden set of slopes is kept back by the benchmark keepers, and the reference runs are generated after the scheme is frozen. The harness reports the transport error on the hidden slopes, the deep water error in a global run and the cost on one 64-core CPU node.

## What exists today

Coarse ocean models use simple overflow schemes that move dense water downslope and mix it with a fixed rule. These improve the deep water in some regions but depend on tuned parameters, and they do not respond correctly to changes in the slope. High-resolution overflow simulations are costly and cover only a few sites.

## Where to start

Set up a small high-resolution overflow simulation on a single slope and measure the dilution. Compare the result with the simple scheme in a coarse model of the same slope. Fit a dilution rule that depends on the slope angle, the density difference and the rotation. Test it on slope shapes held back from fitting, then in a global run.

## What counts

Meets the target if all three lines pass on the hidden slopes and the global run. Partial credit for a scheme that passes the dilution line on one slope type, or one that improves the deep water temperature in one basin but not others.
