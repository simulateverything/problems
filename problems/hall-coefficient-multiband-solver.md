---
id: hall-coefficient-multiband-solver
title: A Hall coefficient solver for multiband correlated metals
short: A solver that predicts the Hall coefficient of a metal with several kinds of electrons, from its band structure and scattering.
field: quantum-matter
tags:
- hall effect
- multiband
- boltzmann
- transport
- correlated metal
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Experimentalists could check whether a measured Hall sign or size fits a given band model, instead of guessing which carriers dominate.
target:
- metric: Hall coefficient vs a reference Boltzmann solver, three-band model, relative error across a temperature range
  goal: ≤ 2 %
- metric: Wall time for a temperature scan of 40 points on a 200 × 200 × 200 k-grid, one 64-core CPU node
  goal: ≤ 10 min
- metric: Hall sign mismatches vs exact reference, 30 held-out band models, count
  goal: ≤ 0
compute: Momentum-grid sums over band velocities and curvatures, repeated for each temperature. A laptop or workstation is enough for a single model.
starting_points:
- name: Wannier90
  url: https://wannier.org
  note: Source of the multiband Wannier models that such a solver would read.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The Hall effect is a sideways voltage that appears when a current flows through a metal in a magnetic field. Its size and sign give clues about which electrons carry the current. In a metal with several kinds of electrons, the sign can flip with temperature, and the two carrier types can partly cancel.

A Boltzmann calculation gives the Hall coefficient from the band structure and the scattering. That works well for simple metals, but for correlated metals the scattering is strongly energy-dependent and the bands may be renormalised. Getting the sign right, not only the size, is part of the test.

The task is a solver that takes a multiband model with scattering rates, and returns the Hall coefficient over a temperature range. It must be checked against a reference Boltzmann solver, and it must get the sign right on held-out models.

## Why it matters

Researchers who study correlated metals and quantum materials use the Hall coefficient to test their band models. A reliable solver lets them see if a model can explain a measured sign change, before they build a longer theory around it.

## The benchmark

Status: **needed**.

Reference data come from a trusted Boltzmann solver run on the same multiband models and scattering rates. The benchmark uses band models fixed after the code is frozen, plus a set of 30 held-out models kept back for the sign test. The harness reports the relative error across the temperature range, the sign agreement, and the wall time for a scan on one reference node.

## What exists today

Boltzmann codes for multiband Hall coefficients exist and are used in many papers. They are accurate when the scattering is simple. For correlated metals, the scattering must be modelled with a self-energy, and results depend strongly on that input. Agreement across codes is seldom tested in a common setup.

## Where to start

- Pick a simple two-band model and reproduce the reference Hall coefficient for constant scattering.
- Add energy-dependent scattering, and check the sign against the reference.
- Build a set of random band models to test sign agreement, and keep a separate held-out set.
- Optimise the momentum-grid sums and report the wall time.

## What counts

Meeting the size and sign targets on the held-out models earns full credit. A solver that gets the size right for constant scattering earns partial credit.
