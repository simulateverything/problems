---
id: pasta-phase-crust-calculator
title: A calculator for pasta-shaped phases in neutron star crusts
short: A tool that computes the shapes nuclear matter takes near the bottom of a neutron star's crust, where it forms rods and sheets.
field: nuclear
tags:
- neutron-stars
- pasta-phases
- crust
- nuclear-matter
- simulation
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Neutron star transport and oscillation models could use the actual pasta structure, rather than assuming a uniform crust.
target:
- metric: Phase boundaries vs a reference set of pasta calculations for 30 fresh dense-matter models, mean absolute error in density
  goal: ≤ 5 %
- metric: Electrical and thermal conductivity estimates vs reference values for the same models, mean relative error
  goal: ≤ 20 %
- metric: Wall time for one model on a 512-cell box, one H100 GPU
  goal: ≤ 1 h
- metric: 'Energy minimum check: fraction of models where the lowest-energy shape matches the reference, same set of 30 models'
  goal: ≥ 90 %
compute: A three-dimensional or Wigner-Seitz cell calculation with many nucleons per cell, repeated for each density and shape. Hours on a GPU for a full model.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Deep in a neutron star's crust, nuclei are squeezed until they merge into rods, sheets and bubbles. This is called pasta. Its shape changes how the crust conducts heat and electricity, and how it oscillates. Computing the shape requires minimising the energy of many nucleons in a cell that repeats in space. Current calculations use simplified cell shapes, and they can miss the true lowest-energy arrangement. The ask is an open calculator that searches over shapes, finds the lowest-energy phase for each density, and reports its conductivity with an error estimate. It must match reference calculations for fresh models.

## Why it matters

Neutron star researchers working on crust transport and oscillations need the structure of the crust for each dense-matter model. On day one, they run the calculator on a model and use the phase boundaries in a transport calculation.

## The benchmark

Status: **needed**.

Reference values come from published pasta calculations for a set of dense-matter models, and from full three-dimensional runs for a few cases. Thirty fresh models form a blind, held-out set kept by benchmark keepers, and the author does not see their reference shapes. The harness checks phase boundaries, conductivities and the lowest-energy shape on that set, and times one model on one H100 GPU.

## What exists today

Pasta phases have been computed with several methods, including Wigner-Seitz cells and molecular dynamics. The methods agree on broad trends, but the set of shapes tested differs, and some calculations miss the lowest-energy shape. Few tools provide an automatic search with convergence checks.

## Where to start

Begin with a Wigner-Seitz cell calculation for the spherical, rod and slab shapes at one density, using a standard energy functional. Compare with the reference phase boundary. Then add a search over more shapes, and a convergence check on cell size. Test on five models before running the blind set.

## What counts

Meeting the target means passing all four lines on the blind models. Partial credit goes to a calculator that matches the reference phase boundaries within 5 % for a set of shapes, with a documented convergence check.
