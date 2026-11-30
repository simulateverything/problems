---
id: pair-instability-explosion-hydro
title: Hydrodynamic model of pair-instability supernovae
short: A fluid simulation of very massive stars that tear themselves apart when electron-positron pairs form in their cores.
field: astrophysics
tags:
- pair-instability
- supernovae
- hydrodynamics
- massive-stars
- explosions
difficulty: 72
benchmark: needed
status: open
reviewed: false
unlocks: Models of the most massive stellar explosions could predict their energy and light, and show which stars leave black holes and which are fully disrupted.
target:
- metric: Explosion energy and ejected mass vs a reference 1D hydrodynamic calculation, 100–250 M☉ progenitors
  goal: ≤ 10%
- metric: Total energy conservation over a full explosion, relative drift
  goal: ≤ 1e-4
- metric: Wall time for one explosion model, one 64-core CPU node
  goal: ≤ 24 h
compute: One model takes a CPU node for a day. A set of progenitor masses takes a few weeks on a cluster.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In very massive stars, the core becomes hot enough that light turns into electron and positron pairs. The pressure drops, the core contracts, and the burning runs away. Depending on the star's mass, the result can be a violent explosion that leaves nothing behind, or a collapse to a black hole. The explosion is driven by nuclear burning and the thermal energy of the gas, and the outcome is very sensitive to the pressure response. Current 1D models use simplified equations of state and burning, and their outcomes differ between codes. The task is to build a hydrodynamic model of these explosions that includes pair physics and burning, reproduces a reference calculation across the mass range, and conserves energy.

## Why it matters

The most massive stars set the upper limit of stellar black hole masses seen by gravitational-wave detectors. Predicting which progenitors explode fixes that limit, and modellers need an explosion model to test their predictions.

## The benchmark

Status: **needed**.

The reference is a published one-dimensional hydrodynamic calculation of pair-instability explosions for progenitors from 100 to 250 M☉, using the same equation of state. Progenitor masses not used in tuning are chosen after the model is frozen. The harness reports the explosion energy and ejected mass errors, the energy drift over a run, and the wall time on one 64-core node.

## What exists today

One-dimensional pair-instability calculations exist and are used to set the mass gap in black hole populations. They differ in their equations of state and burning treatment, and the outcome for some masses depends on which is used. Multi-dimensional calculations of these explosions are rare.

## Where to start

Begin with a single 150 M☉ progenitor and its equation of state including pairs. Check the pressure response against the reference during the first contraction. Then add the explosive burning and compare the energy of the explosion. Extend to other masses only after the single case matches.

## What counts

Meeting the target means matching the reference explosion energy and ejected mass to 10% across the mass range, with energy conserved to 10⁻⁴ and one model in a day on a 64-core node. Partial credit goes to a model that matches the reference for one progenitor mass.
