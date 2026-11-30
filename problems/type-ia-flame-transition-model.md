---
id: type-ia-flame-transition-model
title: Subgrid model for the flame-to-detonation transition in Type Ia supernovae
short: A rule that tells a simulation when a burning flame in a white dwarf turns into a supersonic detonation.
field: astrophysics
tags:
- type-ia-supernova
- turbulent-flames
- detonation
- white-dwarfs
- subgrid-model
difficulty: 62
benchmark: needed
status: open
reviewed: false
unlocks: Simulations of Type Ia explosions could set the transition from flame to detonation without a tuned constant, so that the amount of iron-group material they predict is trustworthy.
target:
- metric: Density at which flame turns into detonation vs a resolved 3D flame reference, 1.0–1.3 × 10⁹ g/cm³ white dwarf
  goal: within 20%
- metric: Kinetic energy of the ejecta at one second vs the same reference, relative error
  goal: ≤ 10%
- metric: Wall time for one explosion model on a 256³ grid, one H100 GPU
  goal: ≤ 24 h
compute: One explosion run takes a GPU for a day. Calibration needs a few dozen runs, so a GPU node for a month.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A Type Ia supernova starts as a slow, turbulent burning flame inside a carbon-oxygen white dwarf. The flame must somehow become a supersonic detonation, because a slow flame alone does not burn enough material to match what we see. The transition depends on turbulence and on how the flame wrinkles at scales far smaller than any simulation grid. Simulations that resolve the flame are very expensive, so they use sub-grid models with a parameter for the transition. The task is to build a sub-grid transition model that follows from the local turbulence and density, and that reproduces the transition found in resolved three-dimensional flame simulations across the white dwarf densities that matter.

## Why it matters

Type Ia supernovae are used to measure cosmic distances. Their brightness depends on how much iron-group material is made, which depends on the transition. A physically based rule removes a free choice from the models used to calibrate those distances.

## The benchmark

Status: **needed**.

The reference is resolved three-dimensional flame simulations at several central densities, run with the same burning model and equation of state. Densities and turbulence levels not used in calibration are held back and computed after the transition model is frozen. The harness reports the transition density error, the kinetic energy error at one second, and the wall time for one run on one H100.

## What exists today

Sub-grid models for the flame and the transition exist and are used in full-star simulations. Their transition density is set by a parameter fitted to a few cases, and it varies between codes. Resolved flame calculations exist for limited conditions, and they agree on the overall picture but differ in fine detail.

## Where to start

Begin with a single central density and a resolved flame simulation at a moderate resolution. Measure the density at which the flame detonates, and compare the local turbulent velocity with it. Build the transition rule from that local quantity and check it at a second density. Add the kinetic energy check last.

## What counts

Meeting the target means placing the transition density within 20% of the resolved reference across the density range, with the kinetic energy within 10%, in a day on one H100. Partial credit goes to a rule that meets the transition target at one central density only.
