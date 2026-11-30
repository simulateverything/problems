---
id: unified-edmf-shallow-convection
title: One scheme for turbulence and shallow clouds together
short: A single framework that treats boundary layer turbulence and shallow clouds as one process, so that they stop being counted separately.
field: climate
tags:
- edmf
- shallow convection
- boundary layer
- unified scheme
- cloud cover
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Models could represent the whole lower atmosphere with one consistent scheme, which removes many of the seams that cause errors in cloud cover.
target:
- metric: Profiles of heat, moisture and cloud in a set of shallow cumulus and stratocumulus cases, against large-eddy simulation references on hidden cases (RMS error)
  goal: ≤ 0.5 K and ≤ 0.5 g/kg
- metric: Cloud fraction across the shallow cloud transition, against the reference (absolute error)
  goal: ≤ 7 percentage points
- metric: Cost per column compared with the separate standard schemes, one 64-core CPU node
  goal: ≤ 1.3 times the standard cost
compute: Weeks of large-eddy simulation for the references. Column and global tests need a few CPU-weeks.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Shallow clouds and boundary layer turbulence are two sides of one process. Turbulent eddies carry heat and moisture upward, and in some places the rising air forms cumulus clouds. In other places the same eddies form a flat stratocumulus deck. In most climate models, the two are handled by separate schemes that exchange information only at the edges.

That separation causes problems at the seams. When the schemes disagree, the model can lose cloud or have too much heat in one layer. Models with separate schemes also struggle to represent the transition from cumulus to stratocumulus, which changes sunlight over large areas.

This problem asks for a unified scheme that treats turbulence and shallow convection in one framework. It should match large-eddy references across the cloud transition and cost little more than the separate schemes.

## Why it matters

Climate modellers would use it on day one to remove seams in the lower atmosphere. The cumulus to stratocumulus transition is an important test of how clouds respond to a warmer and drier climate.

## The benchmark

Status: **needed**.

The reference is large-eddy simulations of shallow cumulus and stratocumulus cases, including the transition between them. A hidden set of cases, generated after the scheme is frozen, is held back by the benchmark keepers. The harness reports the profile errors, the cloud fraction error across the transition and the cost on one 64-core CPU node.

## What exists today

The eddy-diffusivity mass-flux approach is widely used for unified treatment of boundary layer and shallow convection, and CLUBB is an example of a unified scheme. These approaches are still under development. They can make the transition too abrupt or too gradual, and tuning them for one regime often worsens another.

## Where to start

Begin with an existing unified scheme and run the shallow cumulus and stratocumulus cases. Find where the profiles and cloud fraction differ from the reference. Test which closure term is responsible for the transition. Change one term at a time, and check the energy and water budgets after each change. Tune only on training cases.

## What counts

Meets the target if all three lines pass on hidden cases. Partial credit for a scheme that passes the profile line in both regimes, or one that gets the transition right in one case but not in the others.
