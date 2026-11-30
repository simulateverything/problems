---
id: coupled-dark-sector-linear-solver
title: Linear solver for interacting dark matter and dark energy
short: A code that follows dark matter and dark energy when they exchange energy, so that interaction models can be tested against sky data.
field: cosmology
tags:
- interacting-dark-sector
- dark-energy
- dark-matter
- linear-perturbations
- boltzmann
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Tests of whether dark matter and dark energy exchange energy would move from one special case at a time to a full scan of interaction models.
target:
- metric: Max relative difference in C_ℓ^TT and the linear matter power spectrum against a reference solution of the coupled equations, over a grid of coupling strengths and equation of state values
  goal: ≤ 0.2%
- metric: Wall time for one interacting model as a fraction of the reference, one 64-core CPU node
  goal: ≤ 1.5
- metric: 'Energy conservation: relative violation of the total energy-momentum balance over the full evolution, one 64-core CPU node, for each model in the held-out set'
  goal: ≤ 0.01%
compute: CPU work with an existing reference code and a set of hand-checked special cases. Several months of engineering.
starting_points:
- name: hi_class
  url: https://github.com/miguelzuma/hi_class_public
  note: Extends CLASS to modified dark sectors, a useful base for the equations.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Standard cosmology treats dark matter and dark energy as separate and not directly connected. Some models let them exchange energy and momentum. Such a coupling changes how matter clumps and how fast the universe expands, and it can leave traces in the CMB and in galaxy surveys.

Following a coupled model means solving the perturbation equations for both components together, with extra terms that depend on the strength of the coupling and on how the energy is shared. The equations can be stiff, and the choice of how energy is exchanged is itself a model choice that changes the answer.

The problem asks for a linear solver that covers a broad class of coupled models, that conserves total energy and momentum to a stated level, and that matches a reference solution on fresh parameter values.

## Why it matters

Dark energy theorists and survey teams testing for a dark-sector coupling would use it on day one. They could scan coupling models against CMB and lensing data and see which ones are excluded.

## The benchmark

Status: **needed**.

Reference solutions come from a high-precision solver for the coupled equations, on a grid of coupling strengths and equation of state values chosen before freezing. A held-out set of coupling forms and parameter values is chosen by the benchmark keepers after freezing. The harness compares spectra with the reference and checks the energy-momentum balance at each time step. Timings are measured on one 64-core CPU node.

## What exists today

hi_class and CLASS-based codes include some coupled dark-sector models, mostly for specific choices of the energy exchange. Several research codes handle other forms, but each is tuned to a narrow family. A general solver for the whole class, with a conservation check on each model, is not yet a standard tool.

## Where to start

Start from a single coupling form with constant parameters, and reproduce a published reference solution by hand-coded equations. Then add the other coupling forms one at a time, and check energy conservation at each step. Use an implicit integrator for the stiff early epochs. Build a table of tested forms and report which ones the solver handles.

## What counts

Meets the target if all three lines pass on the held-out set. Partial credit for one or two coupling forms met fully, or for correct spectra with conservation met only at fixed coupling.
