---
id: collisionless-shock-pic-gpu
title: GPU particle-in-cell code for collisionless shock injection
short: A fast kinetic simulation of the first moments of a shock, where particles are picked out of the gas to become cosmic rays.
field: astrophysics
tags:
- particle-in-cell
- collisionless-shocks
- gpu
- plasma-physics
- particle-injection
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: The fraction of particles that a shock injects into acceleration could be computed from first principles, which sets the normalisation of cosmic-ray spectra.
target:
- metric: Fraction of ions and electrons injected into acceleration vs a published 2D particle-in-cell reference, quasi-parallel shock
  goal: within 30%
- metric: Energy conservation over a full run, relative drift
  goal: ≤ 1e-3
- metric: Wall time for one 2D run of 10⁴ cells per side, one H100 GPU
  goal: ≤ 3 days
compute: A 2D run takes one GPU for a few days. A parameter study of a few dozen runs takes a GPU node for a month.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A shock in a plasma with a magnetic field does not form by collisions between particles. Its structure is set by electromagnetic waves and instabilities on the scale of the particle's gyration. Only a small fraction of the incoming ions and electrons is picked up by the shock and accelerated, and that fraction sets how many cosmic rays a remnant makes. Particle-in-cell simulations follow each particle and the fields it creates, and they show the injection. They are very costly, and their results depend on the ratio of masses, the Mach number, and the magnetic field angle. The task is to build a GPU particle-in-cell code that reproduces reference injection fractions for quasi-parallel shocks, conserves energy, and runs fast enough for a parameter study.

## Why it matters

Injection sets how much energy cosmic rays take from a remnant. Teams that build cosmic-ray models need the injection fraction as an input, and a code that gives it from first principles removes a free parameter.

## The benchmark

Status: **needed**.

The reference is a published set of two-dimensional particle-in-cell simulations of quasi-parallel shocks at several Mach numbers and magnetic angles. Parameters not used in calibration are chosen after the code is frozen. The harness reports the injection fraction error against the reference, the energy drift over a run, and the wall time of one run on one H100.

## What exists today

Particle-in-cell codes for collisionless shocks are established, and they show injection of a few percent of incoming particles in the quasi-parallel case. Results for ion and electron injection differ between codes at the factor level for some parameters. GPU versions exist, but few have been checked across a matched parameter set.

## Where to start

Begin with a single two-dimensional quasi-parallel shock at one Mach number. Check the energy conservation and the field growth against the published run. Measure the injection fraction and compare. Then vary the Mach number and the magnetic angle.

## What counts

Meeting the target means matching the injection fraction to within 30% of the reference, with energy drift below 10⁻³, and one run in three days on one H100. Partial credit goes to a code that meets the injection target for one parameter set.
