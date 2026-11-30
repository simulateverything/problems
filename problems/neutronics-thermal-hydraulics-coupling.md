---
id: neutronics-thermal-hydraulics-coupling
title: Fast coupling between neutronics and thermal-hydraulics in reactor cores
short: A method that links the neutron calculation and the coolant flow calculation in a reactor core, so that each updates the other quickly and consistently.
field: nuclear
tags:
- neutronics
- thermal-hydraulics
- multiphysics
- coupling
- reactor-core
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Core designers could evaluate power and temperature feedback for every design iteration, instead of one slow coupled run per week.
target:
- metric: Coupled power distribution vs a fully converged reference coupling on 10 fresh core models, mean relative error in assembly power
  goal: ≤ 1 %
- metric: Maximum fuel temperature vs the reference coupled solution on the same models, absolute error
  goal: ≤ 10 K
- metric: Number of full neutronics solves needed to reach convergence, one 64-core CPU node with one H100 GPU
  goal: ≤ 5 solves
- metric: Wall time for one coupled steady-state core solve, one H100 GPU plus one 64-core CPU node
  goal: ≤ 20 min
compute: A few neutronics solves and several thermal-hydraulic solves per coupled case, with each neutronics solve on a GPU.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In a reactor, the neutron population sets the heat, and the heat sets the temperature of the fuel and coolant. The temperature in turn changes the neutron population, because the neutron cross sections depend on temperature. This feedback has to be solved together. Running the two codes back and forth until they agree can take many iterations, and each neutron solve is costly. The ask is an open coupling method that converges in few neutron solves, keeps the power and temperature consistent, and handles cores with many assemblies. It must match a fully converged reference solution on fresh core models.

## Why it matters

Reactor safety analysts need the power and temperature of each fuel pin under feedback. On day one, an analyst runs a coupled solve for a core design and reads off the hottest fuel temperature against the limit.

## The benchmark

Status: **needed**.

Reference values come from fully converged coupled solutions for ten core models, produced with a reference neutronics code and a reference thermal-hydraulic code. Benchmark keepers hold back ten fresh core models as a blind set, and the author does not see their reference solutions. The harness compares power and fuel temperature, counts neutronics solves, and times one coupled case on the reference hardware.

## What exists today

Coupled neutronics and thermal-hydraulics are used in several production and research codes, often with simple iteration schemes. Convergence can need many outer iterations, and the coupling is often limited to a few assemblies. Open tools that handle full cores with a clear convergence check are fewer.

## Where to start

Couple a simple two-dimensional assembly model with a single-channel coolant model and an iterative scheme. Measure how many outer iterations it needs. Then add an acceleration method, such as a nonlinear extrapolation of the power, and compare the iteration count. Extend to a full core model, and check the blind set last.

## What counts

Meeting the target means passing all four lines on the blind core models. Partial credit goes to a coupling that converges to within 2 % of the reference power distribution on a two-dimensional assembly with fewer than 10 neutronics solves.
