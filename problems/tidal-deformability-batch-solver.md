---
id: tidal-deformability-batch-solver
title: A batch solver for neutron star structure and tidal deformability
short: A tool that computes the size, mass and tidal response of neutron stars for thousands of dense-matter models at once.
field: nuclear
tags:
- neutron-stars
- tidal-deformability
- tov-equations
- gpu
- batch
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: Analysts of gravitational-wave data could compare thousands of dense-matter models in one run, instead of a few at a time.
target:
- metric: Maximum mass and radius for a fixed star vs a reference solver on 200 fresh equations of state, mean relative error
  goal: ≤ 0.1 %
- metric: Tidal deformability at 1.4 solar masses vs the reference solver on the same equations of state, mean relative error
  goal: ≤ 0.5 %
- metric: Wall time for 10⁴ equations of state, each with a mass sequence of 100 stars, one H100 GPU
  goal: ≤ 30 min
- metric: 'Licence: OSI-approved, builds from source'
  goal: pass
compute: Solving the relativistic stellar structure equations for each star in a sequence, for each equation of state. Cheap per star, with a large total.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A neutron star's mass, radius and tidal response are set by its equation of state, which is the pressure-density relation of its matter. The stellar structure equations are solved outward from the centre, and they must be solved again for each star in a mass sequence. The tidal response also needs an extra equation. Gravitational-wave analyses compare many such models with the data, so a large number of solves is needed. The ask is an open batch solver that runs these calculations on a GPU, matches a reference solver on fresh equations of state, and returns the tidal deformability for each star.

## Why it matters

Gravitational-wave and neutron star researchers compare thousands of equations of state with observations. On day one, a researcher runs the batch on a library of models and reads off the tidal deformability for each.

## The benchmark

Status: **needed**.

Reference values come from an established open structure solver run on fresh equations of state, which benchmark keepers hold back as a blind set. The author does not see their outputs. The harness compares mass, radius and tidal deformability on that set, and times 10⁴ equations of state with 100 stars each on one H100 GPU.

## What exists today

Open solvers for neutron star structure and tidal response are well tested and widely used. They solve one equation of state at a time on a CPU, which is slow for large libraries. GPU batch versions exist only in a few research codes.

## Where to start

Write the structure equations with a standard integrator and check the maximum mass against a reference solver for one equation of state. Add the tidal equation and check the deformability at 1.4 solar masses. Then batch equations of state across GPU threads, with one thread per star. Keep the mass sequence as an output so that the stars can be checked by hand.

## What counts

Meeting the target means passing all four lines on the blind equations of state. Partial credit goes to a batch solver that matches the maximum mass and radius within 0.1 % on fresh equations of state, even if the speed line is missed.
