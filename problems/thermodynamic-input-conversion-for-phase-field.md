---
id: thermodynamic-input-conversion-for-phase-field
title: Automatic thermodynamic inputs for phase-field models
short: A tool that turns standard alloy thermodynamic data into the energy inputs a phase-field model needs, so that the model does not have to be set up by hand.
field: materials
tags:
- phase-field
- calphad
- thermodynamics
- alloys
- workflow
difficulty: 48
benchmark: needed
status: open
reviewed: false
unlocks: A metallurgist could move from an alloy composition to a phase-field run in a day, with the thermodynamic link checked automatically.
target:
- metric: Free energy curves for a binary alloy, against the reference thermodynamic database values at the same temperatures
  goal: Error ≤ 1 % of the energy range
- metric: Predicted equilibrium phase compositions for three held-out alloys, against measured or reference equilibrium values
  goal: Within 0.01 mole fraction
- metric: Time from a composition and temperature to a ready phase-field input, one laptop CPU
  goal: ≤ 5 minutes
compute: A laptop for each conversion. Thermodynamic databases are read as static files, so no new calculations are needed for each run.
starting_points:
- name: pycalphad
  url: https://github.com/pycalphad/pycalphad
  note: An open Python library that reads thermodynamic databases and computes equilibrium, which can serve as the reference.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A phase-field model of an alloy needs the free energy of each phase as a function of composition and temperature. Those energies are usually set by hand from a thermodynamic database, or fitted to one alloy. That step is slow and a common source of mistakes, because each phase needs its own expression and the units must match the model.

Thermodynamic databases already hold the energies for many alloys in a standard format. What is missing is a reliable converter, which takes a database and a composition range and returns a model-ready energy function, with checks that it agrees with the database.

The ask is a tool that reads a standard thermodynamic database, builds the free energy functions that a phase-field code expects, and tests them against equilibrium results from a reference library. It should state clearly when a phase is outside the database range.

## Why it matters

Materials modellers who run phase-field simulations of solidification and precipitation would use it on day one. They would choose an alloy, get the energy inputs in minutes, and move straight to the microstructure runs.

## The benchmark

Status: **needed**.

Reference data are the free energies and equilibrium compositions from a published thermodynamic database, computed by an established equilibrium code. The benchmark keepers hold back three alloys that are not released to developers. Measured equilibrium compositions from published phase diagram studies are used where available.

The harness reports the free energy error, the equilibrium composition error on held-out alloys, and the conversion time on one laptop CPU.

## What exists today

Equilibrium libraries such as pycalphad read thermodynamic databases and compute phase equilibria, but they do not produce the energy functions in the form a phase-field code needs. Some phase-field frameworks include manual interfaces for specific databases. A general converter with automatic checks is not known to me as an open tool.

## Where to start

Start with a single binary alloy and one phase, and use pycalphad as the reference. Convert the Gibbs energy into the form a phase-field code expects, and check that it reproduces the reference energies within the error. Then add a second phase and a two-phase region test. Keep the conversion output in a plain file with units written down, so that errors are easy to find.

## What counts

Meeting the target needs the energy agreement, the composition agreement on held-out alloys and the conversion time together. Partial results are a correct conversion for one binary single-phase system, and a two-phase test that matches the reference.
