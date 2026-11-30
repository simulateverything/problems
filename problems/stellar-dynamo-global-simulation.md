---
id: stellar-dynamo-global-simulation
title: Global dynamo simulation of a Sun-like star
short: A 3D simulation of the moving, electrically conducting gas inside a Sun-like star that generates its magnetic field.
field: astrophysics
tags:
- stellar-dynamo
- mhd
- magnetic-fields
- 3d-simulation
- gpu
difficulty: 82
benchmark: needed
status: open
reviewed: false
unlocks: Magnetic cycles and field strengths of stars could be predicted from their rotation and mass, instead of being fitted to activity records.
target:
- metric: Magnetic cycle period of a Sun-like model vs the solar cycle and published stellar activity cycles, relative error
  goal: ≤ 20%
- metric: Surface magnetic field strength, ratio to the reference simulation at the same rotation rate
  goal: within a factor of 2
- metric: Wall time for 100 rotation periods at 512³ grid resolution, one 128-GPU node
  goal: ≤ 30 days
compute: A single long run takes a 128-GPU node for a month. Parameter studies need many such runs, so a cluster for a year.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The Sun's magnetic field is made by motion inside it. Hot plasma convects in the outer third of the star, and rotation and convection twist and stretch the field so that it grows and reverses over an eleven-year cycle. Global simulations of this process can show a cycle, but they must run for many rotations and resolve turbulent flows, which is costly. Their results depend on numerical choices, such as the viscosity and the resolution. The task is to build a global magnetohydrodynamic model of a Sun-like star that produces a stable cycle of realistic length and field strength, with its numerical choices shown to have only small effects on the result.

## Why it matters

Activity cycles of stars affect the habitability of planets, the space weather they produce and their brightness. Predicting these from a physical model would let astronomers estimate them for stars that have not been monitored.

## The benchmark

Status: **needed**.

The reference is the observed solar cycle and published activity cycle periods of Sun-like stars. Simulations at two resolutions and two numerical schemes give an internal reference for convergence. A rotation rate and stellar model not used to tune the simulation are held out and set after the code is frozen. The harness reports the cycle period, field strength ratios, and wall time for 100 rotations on a 128-GPU node.

## What exists today

Several research codes produce global dynamo cycles in rotating spheres and shells, with periods of the right order for some parameter choices. Field strengths are often too weak or too strong for the rotation rates. Few simulations resolve the full range of turbulent scales for a Sun-like star, and results depend strongly on the resolution.

## Where to start

Begin with a rotating convective shell at a moderate resolution and a fixed rotation rate, and confirm that it generates a field. Find the parameter range that gives a regular cycle. Then increase the resolution and show that the cycle period changes by less than the target. Apply the same settings to a second rotation rate.

## What counts

Meeting the target means a cycle period within 20% of the solar and stellar reference values, and field strengths within a factor of 2 of the reference simulation, in a month on a 128-GPU node. Partial credit goes to a stable cycle without the field strength check, or to a model that matches the period for solar rotation only.
