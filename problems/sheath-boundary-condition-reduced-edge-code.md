---
id: sheath-boundary-condition-reduced-edge-code
title: Accurate sheath boundary condition for reduced edge fluid codes
short: A correct way for fast edge models to handle the thin layer where plasma meets a wall, checked against a detailed kinetic calculation.
field: plasma
tags:
- sheath
- boundary condition
- edge plasma
- kinetic
- fluid
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Fast edge codes could give the same wall heat and particle fluxes as the detailed kinetic calculations, without the cost of resolving the sheath.
target:
- metric: Sheath heat transmission coefficient vs kinetic particle-in-cell reference, across a range of wall angles and temperature ratios, relative error
  goal: ≤ 10 %
- metric: Particle flux to the wall vs kinetic reference on a held-out 2D test, relative error
  goal: ≤ 10 %
- metric: Overhead added to a fluid edge run, one 64-core CPU node
  goal: ≤ 5 %
compute: A few thousand CPU-hours of kinetic reference runs. The final model adds a few lines to an existing fluid code.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Where the plasma meets a wall, a thin layer called the sheath forms. Its width is a few electron Debye lengths, which is much smaller than any grid a fluid edge code can afford. Fluid codes therefore replace the sheath with a boundary condition that sets the particle flux and the energy each particle carries to the wall.

The usual conditions are simple and rest on assumptions about the plasma and wall. They can be off when the electron temperature or the wall angle differs from what the condition was built for, and the error shows up directly in the wall heat flux.

The problem asks for a sheath boundary condition that matches kinetic calculations across a range of wall angles and temperature ratios, and that adds little cost to a fluid code.

## Why it matters

Divertor and wall modelers depend on the sheath to predict the heat each surface receives. On day one, a team could swap the condition into an edge code and see how the wall loads change across their design range.

## The benchmark

Status: **needed**.

The reference is a set of kinetic particle-in-cell sheath calculations for a range of wall angles and electron-to-ion temperature ratios, generated before the condition is built. A held-out set of angles and ratios is generated after the condition is frozen. The harness reports the heat transmission and particle flux errors, and times the added cost in a fluid run on one 64-core node.

## What exists today

The standard sheath boundary conditions are widely used in edge codes and are matched to kinetic results in simple geometries. Their accuracy is less clear for oblique walls and for strong temperature asymmetry. Kinetic sheath calculations are accurate but expensive, and they are not used in production runs.

## Where to start

Start with the standard condition and measure its error against the kinetic reference over the range. Find the angles and ratios where it fails. Derive a correction that depends on those two variables, and test it on the held-out set. Check that the fluid run still conserves particles and energy with the new condition. Report the error across the full range, not only the average.

## What counts

A condition that meets the heat transmission, particle flux and overhead targets on the held-out set meets the problem. Partial credit goes to a condition that is correct at normal incidence only, or one that matches the reference but adds more than the allowed overhead.
