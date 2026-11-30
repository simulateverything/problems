---
id: global-particle-in-cell-gyrokinetic-gpu
title: Global gyrokinetic particle code on GPUs with electromagnetic physics
short: A GPU code that follows the turbulence across a whole fusion plasma, not one thin tube, including the magnetic flutter that the simple models leave out.
field: plasma
tags:
- gyrokinetics
- particle-in-cell
- gpu
- global simulation
- electromagnetic
difficulty: 72
benchmark: needed
status: open
reviewed: false
unlocks: Edge-to-core turbulence predictions that do not depend on a guess about where the simulated region should end.
target:
- metric: Ion heat flux vs XGC on the reference global case, relative difference
  goal: ≤ 10 %
- metric: Electromagnetic (magnetic flutter) contribution to the heat flux vs XGC on the same case
  goal: Same sign and within 25 %
- metric: Wall time for the reference global case to steady state, one 8-GPU node
  goal: ≤ 48 h
compute: A few thousand GPU-hours for development and validation on an 8-GPU node class machine, plus reference runs from an existing global code.
starting_points:
- name: GENE
  url: https://genecode.org
  note: A local gyrokinetic code. Useful to check the local limit of the global model.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most turbulence codes simulate one small, thin piece of the plasma, then assume the rest behaves the same way. That assumption breaks near the plasma edge, where the magnetic field and the plasma profiles change quickly. Global codes simulate the whole cross-section at once, which is much more expensive.

Particle-in-cell methods follow many simulated particles through the electric and magnetic fields. They are a natural fit for GPUs, but the electromagnetic effects, where the magnetic field itself bends with the turbulence, add a costly solve at each step.

The problem asks for a GPU global gyrokinetic code that keeps the electromagnetic effects and reproduces an established global code on a reference case, within a day on one node.

## Why it matters

Pedestal and edge groups need heat-flux predictions that include the edge, because the edge sets the boundary of the whole discharge. On day one, a group could test a pedestal design against turbulence that the local models cannot resolve.

## The benchmark

Status: **needed**.

The reference is a published global case from an established code, with its heat fluxes and the electromagnetic contribution. The harness runs the new code on that case and on one held-out case with different profiles, generated after the code is frozen. Both are compared to the reference code run on the same inputs.

The timing test runs on one 8-GPU node and reports wall time to a steady state, along with the averaging window.

## What exists today

XGC is the established global gyrokinetic code for edge plasma and has GPU support. Other global codes exist for the core and for edge turbulence. Each is run by a small group with its own settings, and results across codes are not routinely cross-checked on a shared case. Electromagnetic global simulations are much more expensive than electrostatic ones, so many studies drop that physics.

## Where to start

Begin by reproducing the electrostatic global case on the GPU before adding electromagnetic terms. Read the public description of XGC for how its field solver and particle push are organized. Profile the particle push and the field solve separately, since they usually need different GPU strategies. Check energy and particle conservation at every stage. Compare each added term against the reference, not only the final heat flux.

## What counts

A code that meets the heat flux and timing targets on the held-out case meets the problem. Partial credit goes to an electrostatic global code that matches the reference, or to an electromagnetic code that matches the local limit but not the full global case.
