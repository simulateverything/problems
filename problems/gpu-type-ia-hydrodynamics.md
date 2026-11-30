---
id: gpu-type-ia-hydrodynamics
title: GPU hydrodynamics code for thermonuclear white dwarf explosions
short: A fast fluid simulation of a white dwarf blowing up, written to run on modern graphics processors.
field: astrophysics
tags:
- hydrodynamics
- type-ia-supernova
- gpu
- white-dwarfs
- shock-capturing
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Explosion models could be run in two and three dimensions for many white dwarf masses and compositions, instead of a few showcase runs.
target:
- metric: Kinetic energy and density profile of the ejecta at one second vs a reference 2D code on the same setup, relative error
  goal: ≤ 3%
- metric: Conservation of total mass and energy over a full explosion, relative drift
  goal: ≤ 1e-6
- metric: Wall time for one 2D explosion on a 1024 × 1024 grid, one H100 GPU
  goal: ≤ 6 h
compute: A 2D explosion takes one GPU for hours. A small study of masses and compositions takes a GPU node for a week.
starting_points:
- name: Castro
  url: https://github.com/AMReX-Astro/Castro
  note: An astrophysics hydrodynamics code on adaptive grids, a reference for what a GPU port must match.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A white dwarf that explodes is a sphere of carbon and oxygen, a few thousand kilometres across, that burns in a fraction of a second. The fluid flow is compressible and includes strong shocks, and the burning releases energy that drives the flow. Many simulations of these explosions are run on central processors and take weeks for a single model. A GPU hydrodynamics code that handles the same physics, with conservation at round-off and a documented accuracy, would make surveys of white dwarf masses and compositions practical. The task is to build and test such a code, with a simplified burning model, that matches a reference 2D code on the same setup and conserves mass and energy.

## Why it matters

Teams that model Type Ia explosions for cosmology need many explosion models to span the white dwarf population. A faster code lets them run the full set and see how the brightness depends on the initial star.

## The benchmark

Status: **needed**.

The reference is a published two-dimensional explosion calculation with the same setup, equation of state and burning model, run at matching resolution on a CPU cluster. The test set of white dwarf masses and compositions is chosen after the code is frozen, with some not used in the code tests. The harness reports the ejecta profile errors against the reference, the conservation drift over a run, and the wall time for one 2D explosion on one H100.

## What exists today

Several research codes simulate white dwarf explosions in two and three dimensions, including adaptive-grid codes that run on GPUs. Their results agree for standard set-ups, and runs of full sets of models take months on CPU clusters. Few report conservation and reference agreement for a common set of tests.

## Where to start

Begin with the Sod shock tube and a spherical blast wave to check shock capturing and conservation. Then add gravity and the equation of state of a degenerate white dwarf. Add the simplified burning model and compare the ejecta profile with the reference at one mass. Move the code to the GPU only after the CPU version passes.

## What counts

Meeting the target means matching the reference ejecta profile within 3%, conserving mass and energy to 10⁻⁶, and one 2D explosion in six hours on one H100. Partial credit goes to a code that passes the shock and conservation tests on the CPU only.
