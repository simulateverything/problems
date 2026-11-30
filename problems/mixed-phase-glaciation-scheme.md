---
id: mixed-phase-glaciation-scheme
title: How supercooled cloud water turns to ice
short: A scheme for mixed clouds, where liquid drops and ice crystals sit together, showing how fast the ice grows at the drops' expense.
field: climate
tags:
- mixed-phase clouds
- wegener-bergeron-findeisen
- supercooled water
- ice growth
- cloud microphysics
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Climate models could say how long supercooled clouds last, which controls how much sunlight they reflect.
target:
- metric: Glaciation rate of mixed-phase clouds, against laboratory and detailed-model reference rates (relative error)
  goal: ≤ 25 %
- metric: Lifetime of supercooled liquid water in a test cloud, against a large-eddy simulation reference (relative error)
  goal: ≤ 15 %
- metric: Cost per grid column compared with the standard scheme, one 64-core CPU node
  goal: ≤ 2 times the standard cost
compute: A few GPU-weeks to generate large-eddy simulation references. The scheme itself is cheap to run.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Clouds in the middle latitudes often hold liquid water below freezing. When ice crystals are present, they grow at the expense of the liquid drops. Water vapour moves from the drops to the ice, because ice has a lower vapour pressure. This is the Wegener-Bergeron-Findeisen process, and it decides whether a cloud rains or dries out.

Climate models treat this process in a few simple ways. The results depend strongly on how many ice crystals form, and on how fast they grow. Models disagree on how much supercooled liquid survives, and that changes how bright clouds are.

This problem asks for a mixed-phase scheme that treats liquid and ice together, gets the glaciation rate right against detailed references, and keeps the right amount of liquid in test clouds.

## Why it matters

Climate modellers would use it on day one to test how much sunlight clouds reflect in cold regions. Atmospheric scientists would use it to explain why some clouds rain and others do not.

## The benchmark

Status: **needed**.

The reference is laboratory and detailed-model glaciation rates for a set of temperatures and ice amounts, plus large-eddy simulations of mixed-phase cloud cases. Some cases are generated after the scheme is frozen, and the benchmark keepers hold them back. The harness reports the glaciation rate error, the liquid lifetime error and the cost per grid column on one 64-core CPU node.

## What exists today

Climate models use a few schemes for mixed-phase clouds. They are simple and fast, but they depend on assumed ice numbers, and models disagree strongly on the amount of supercooled liquid. Large-eddy simulations include more detail but are too costly for climate grids. The glaciation rate is among the most uncertain parts of cloud physics.

## Where to start

Set up a small mixed-phase box model and compare its glaciation rate with published laboratory rates at several temperatures. Find which inputs, such as ice number and vapour excess, control most of the error. Fit a physically based rate with a few parameters. Then test the scheme inside a one-dimensional cloud model and compare liquid lifetimes with a reference run.

## What counts

Meets the target if all three lines pass on held-out cases. Partial credit for a scheme that passes the glaciation rate line alone, or one that is right for one cloud type but not for all.
