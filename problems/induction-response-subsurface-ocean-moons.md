---
id: induction-response-subsurface-ocean-moons
title: Magnetic induction from subsurface oceans in moons
short: A model of the magnetic signal that a moon's salty ocean creates when a planet's magnetic field changes around it.
field: earth
tags:
- electromagnetic-induction
- subsurface-ocean
- icy-moons
- magnetometry
- forward-model
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Magnetometer teams could read the depth and salinity of an ocean from a flyby's data in a few hours of computing.
target:
- metric: Induced dipole response for layered spheres and thin shells vs. analytic solutions, relative error
  goal: ≤ 1 %
- metric: Induced field at spacecraft positions for a 3D ocean with varying shell thickness vs. a finer 3D reference solution, relative error
  goal: ≤ 5 %
- metric: Wall time for one 3D forward model on a 10⁶-cell grid, one 32-core CPU node
  goal: ≤ 10 min
compute: Analytic layered models run instantly. A 3D model on a fine grid takes minutes to an hour. Inversions need many forward runs, so a surrogate helps.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A moon that sits in a changing magnetic field, such as Jupiter's field as it rotates, can carry an induced field. A conducting layer, such as a salty ocean under an ice shell, responds to the change by creating its own field. Measuring that induced field from a spacecraft can reveal whether the ocean exists, how deep it is and how salty it is.

The forward calculation is hard in 3D. The ocean may have uneven shell thickness, the magnetic environment is not uniform, and the conductivity depends on salt content and temperature. Thin-shell models are fast but miss these effects. Full 3D models on fine grids take a long time per case.

The ask is a fast and accurate forward model for the induced magnetic field of a moon with a 3D conducting ocean, checked against analytic solutions and a fine reference solver. It should be usable for fitting real magnetometer data.

## Why it matters

Magnetometer teams and planetary geophysicists use the model to test whether a moon's induced signal matches an ocean, and at what depth. On day one they would fit it to a flyby's data and see whether the ocean depth is well determined.

## The benchmark

Status: **needed**.

Analytic solutions for layered spheres and thin shells check the basic physics. For 3D cases, a fine-grid reference solver computes the induced field for a hidden set of ocean geometries and conductivity profiles kept by the benchmark keepers. The harness compares the induced field at a set of spacecraft positions and reports the relative error. Speed is measured on one 32-core CPU node.

## What exists today

Layered-sphere and thin-shell models are routinely used to interpret moon magnetometer data, and they are fast. Full 3D electromagnetic codes exist in the geophysics community and can handle complex geometry, but they are slow and often need expert set-up. Few studies have compared these approaches on a common set of 3D ocean cases, so the error of the simple models is not well mapped.

## Where to start

Reproduce the layered-sphere response first, using the analytic transfer function, then check a finite-element or finite-difference 3D solver against it. Build 3D test ocean shapes with known answers, and measure how the induced field changes with mesh size. Once the solver is stable, build a surrogate on its forward runs for use in fitting.

## What counts

The target is met when the solver passes the analytic checks, the 3D reference comparison and the runtime line. Partial credit goes to the layered-sphere check, and to a 3D model with a flat ocean.
