---
id: gpu-neutrino-transport-core-collapse
title: GPU neutrino transport for core-collapse supernova simulations
short: A fast way to follow the neutrinos streaming out of a collapsing star's core, which decides whether the star explodes.
field: astrophysics
tags:
- core-collapse
- neutrino-transport
- supernovae
- gpu
- radiation-hydrodynamics
difficulty: 85
benchmark: needed
status: open
reviewed: false
unlocks: Simulations could follow neutrino-driven explosions in three dimensions for the full run, so that the explosion energy and the neutrino signal are predicted rather than assumed.
target:
- metric: Neutrino luminosity and mean energy vs a full transport reference, 1D collapse of a 15 M☉ progenitor
  goal: ≤ 5% error
- metric: Shock radius at 300 milliseconds after bounce vs the same reference, relative error
  goal: ≤ 10%
- metric: Wall time for 1 s of post-bounce evolution in 3D, one H100 GPU
  goal: ≤ 2 weeks
compute: A 3D explosion run takes a GPU node for weeks. Testing and calibration need several hundred 1D runs on a cluster.
starting_points:
- name: AMReX
  url: https://github.com/AMReX-Codes/amrex
  note: A grid framework for GPU simulations that a new transport solver could be built on.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When a massive star's iron core collapses, most of the released energy leaves as neutrinos. Whether the star explodes depends on how a small fraction of these neutrinos is absorbed by the gas behind the shock, and that depends on how the neutrinos move through the stellar material. Solving the full transport problem means following neutrinos at several energies and directions across the star, and it is the most expensive part of the simulation. Current codes use approximations or coarse energy groups. The task is to build a neutrino transport solver that runs on the GPU, handles the energy and angle dependence, and reproduces a full reference calculation of the luminosities and shock radius. Then it must be fast enough to run three-dimensional explosions in full.

## Why it matters

Supernova modellers need the neutrino heating to predict explosion energies and the remnant mass. The neutrino signal is also what detectors on Earth would record. A faster solver lets these predictions be tested against observed explosions.

## The benchmark

Status: **needed**.

The reference is a full multi-group transport calculation of spherically symmetric collapse for a 15 M☉ progenitor, with published neutrino interaction rates. A second progenitor not used in tuning is held back and computed after the solver is frozen. The harness reports the luminosity, mean energy and shock radius errors against the reference, and the wall time for one second of 3D evolution on one H100.

## What exists today

Several research codes solve neutrino transport for supernovae, including some in three dimensions, but most use approximate or limited-energy schemes, and full transport in 3D is rare. Explosion outcomes are sensitive to these approximations. Results from different codes agree on whether some progenitors explode but differ in details.

## Where to start

Begin with spherically symmetric collapse and a single neutrino energy group. Check the luminosity against the reference, then add the energy groups and the angular dependence one at a time. Move the solver to the GPU and confirm that the energy budget is conserved to round-off. Only then run a 3D test.

## What counts

Meeting the target means matching the reference luminosities within 5% and the shock radius within 10%, with one second of 3D evolution in two weeks on one H100. Partial credit goes to a 1D solver that meets the luminosity target alone, or a 3D solver that runs but misses the shock radius target.
