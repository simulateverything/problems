---
id: gpu-discrete-ordinates-shielding
title: A GPU discrete ordinates solver for three-dimensional shielding
short: A deterministic radiation transport solver that computes how neutrons and gamma rays pass through a three-dimensional shield, without statistical noise.
field: nuclear
tags:
- shielding
- discrete-ordinates
- deterministic-transport
- gpu
- radiation
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Shielding designers could compute dose maps for a whole facility in a day, with the noise-free results needed for regulatory checks.
target:
- metric: Dose rate at 20 detector points vs a reference Monte Carlo run on fresh shield models, mean relative error
  goal: ≤ 10 %
- metric: Neutron flux through a deep shield vs the same reference, mean relative error at the 10 deepest points
  goal: ≤ 20 %
- metric: Wall time for a three-dimensional shield model with 10⁸ mesh cells and 48 angular directions, one H100 GPU
  goal: ≤ 2 h
- metric: 'Licence: OSI-approved, builds from source'
  goal: pass
compute: Iterative sweeps over a large three-dimensional mesh with many angles and energy groups. Hours on one GPU for a full facility.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A shield must reduce neutron and gamma radiation to safe levels at every point outside it. Deterministic methods solve the transport equation on a mesh of space, angle and energy. They give smooth answers everywhere, including places where Monte Carlo runs would take a very long time to converge. However, the mesh and angular grid are large in three dimensions, and the solves are slow on a CPU. The ask is an open GPU solver that handles a three-dimensional shield with deep penetration, matches reference Monte Carlo doses on fresh models, and gives dose maps quickly enough for design work.

## Why it matters

Shielding designers for reactors, accelerators and fusion devices need dose maps for each design. On day one, a designer runs the solver on a shield layout and checks dose rates at the points that matter to staff.

## The benchmark

Status: **needed**.

Reference values come from reference Monte Carlo runs on fresh shield models, generated after the solver is frozen. Benchmark keepers hold back twenty detector points on a blind set of models, and the author does not see the reference doses. The harness compares dose rates and deep-penetration fluxes at those points, and times one model on one H100 GPU.

## What exists today

Deterministic shielding codes are widely used in the nuclear industry and in fusion design, with good accuracy on well-tested geometries. Their cost in three dimensions is high, and their results can depend on the angular and energy discretisation. GPU versions are available only in research form.

## Where to start

Solve a one-dimensional slab shield for neutrons, and compare the flux with an analytic benchmark. Then extend to a two-dimensional geometry with a cylindrical source. Port the sweeps to the GPU and check the timing. Add the three-dimensional geometry and the blind models last.

## What counts

Meeting the target means passing all four lines on the blind models. Partial credit goes to a solver that matches the slab benchmark and a two-dimensional dose map within 10 % of the reference.
