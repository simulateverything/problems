---
id: stacked-die-transient-electrothermal-cosim
title: Transient electro-thermal co-simulation for stacked dies
short: A simulator that runs the electrical and heat behaviour of 3D-stacked chips together, so power and temperature can affect each other over time.
field: electronics
tags:
- 3d stacking
- electrothermal
- co-simulation
- transient
- chip thermal
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Teams could find thermal throttling and failures in stacked-memory or stacked-logic designs before tape-out.
target:
- metric: Peak temperature over a 10 ms workload, error vs fully coupled reference on held-out stacks
  goal: ≤ 5 %
- metric: Power-temperature feedback check vs fully coupled reference on five held-out stacks, maximum error
  goal: ≤ 2 %
- metric: Wall time for a 10 ms simulation of a four-die stack, one H100 GPU
  goal: ≤ 2 h
compute: One GPU for the coupled solve and a CPU node for setup. Full reference runs take days.
starting_points:
- name: ngspice
  url: https://ngspice.sourceforge.io
  note: An open circuit simulator for the electrical side, which can be coupled to a thermal solver.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Stacking dies on top of each other shortens wires and packs more logic into less space. It also traps heat. The power of each die raises the temperature of the others, and higher temperature changes leakage and speed, which changes power again.

Electrical and thermal models are usually run separately, with fixed assumptions passed between them. That misses the feedback, especially in short bursts of work. A correct model has to step both together in time, and the coupling must stay stable.

The task is an open simulator that runs electrical and thermal models together over workloads of milliseconds. It is checked against fully coupled references on held-out stacks.

## Why it matters

Designers of 3D-stacked memory and logic would use it to check throttling and peak temperatures for each workload. On day one they could compare stack options and workloads, and choose which designs need a full coupled run.

## The benchmark

Status: **needed**.

Reference solutions are fully coupled runs of an electrical circuit model and a finite-element thermal model, with a time step small enough to converge. Five held-out stacks, defined after the code is frozen, test generalisation. Workload traces come from synthetic patterns recorded with the release. Timing is on one H100 GPU for a four-die stack over 10 ms. Report the time step and mesh.

## What exists today

Electrical and thermal tools for 3D chips exist in industry and in research, but most are closed or use a loose, one-way coupling. Open coupled tools are limited in scope. Loose coupling is common and often adequate for slow workloads; tight, open, validated coupling for fast bursts is not widely available.

## Where to start

Begin with two dies and a simple power-to-temperature model. Couple them in one loop with a fixed small time step and check against a fully coupled reference. Check stability by halving the step. Then add the third and fourth dies and a realistic leakage model. Only afterwards speed up the GPU solve. Keep the workloads and their traces in the release.

## What counts

A solution meets the target when held-out errors are within limits and the four-die run finishes in time. Partial credit for a stable two-die coupled run and for matching the reference on one stack.
