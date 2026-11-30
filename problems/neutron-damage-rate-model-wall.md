---
id: neutron-damage-rate-model-wall
title: Damage rate model for plasma-facing components
short: A model that predicts how fast high-energy particles damage the atomic structure of wall components, which shortens their service life.
field: plasma
tags:
- radiation damage
- displacements per atom
- plasma-facing materials
- fusion
- wall
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Component designers could compare damage rates for each wall and divertor design, and plan replacements from the numbers.
target:
- metric: Displacements per atom rate vs a reference binary-collision or molecular dynamics damage calculation, benchmark spectra
  goal: Within 15%
- metric: Wall time for one component, one 8-core CPU node
  goal: ≤ 10 min
- metric: Runs the shared spectrum and geometry formats, pass/fail
  goal: All benchmark cases run
compute: The model needs a transport calculation of particles through the component and a damage calculation per energy. A component run takes minutes on a small node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Fast particles from the plasma and from fusion reactions hit the walls and knock atoms out of their places. These displacements build up as damage, which hardens and embrittles the material. The rate of damage sets how long a component lasts before it must be replaced.

The usual measure is displacements per atom. It depends on the energy spectrum of the particles, the shape of the component, and the material. Simple estimates are fast, but they ignore how the particles are shielded and scattered by the structure.

This problem asks for a damage-rate model that uses a particle transport calculation to give displacements per atom across a component. It must match a reference damage calculation on benchmark spectra and run a component in minutes.

## Why it matters

Component designers need damage rates to choose materials and set replacement intervals. On day one, a team would run the model on two divertor designs and see which one has the lower damage rate at its hottest tile.

## The benchmark

Status: **needed**.

Reference data are displacements per atom from a reference transport and damage calculation on a public set of spectra and component geometries. A held-out set of spectra and geometries is generated with a fixed seed after the model is frozen, and each is checked against the reference calculation on the same inputs.

The harness reports damage-rate error and wall time on one 8-core CPU node.

## What exists today

Reference transport codes and damage calculations are established, and damage rates are routinely estimated for designs. The integration of transport and damage for complex components is slow and not always shared. Honest status: the physics is well known, but a fast, open model that handles full component geometries is not standard.

## Where to start

Start with a particle transport code for a simple slab of the wall material, and compute the displacement rate per energy using a published damage model. Extend to a simple component geometry, then to the benchmark geometries. Compare the rates with the reference calculation on held-out spectra, and report the spectra where the error is largest.

## What counts

A model that meets the damage-rate target on held-out cases and runs a component in ten minutes on one 8-core node meets the goal. Partial credit goes to a model that meets the target for slabs only.
