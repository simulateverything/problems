---
id: adaptive-mesh-precipitate-coarsening
title: Adaptive-mesh phase-field for precipitate coarsening
short: A faster computer model of small particles that grow and coarsen inside an alloy, which spends computing effort only where the particle edges are.
field: materials
tags:
- phase-field
- precipitation
- coarsening
- adaptive-mesh
- alloys
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Alloy designers could predict how long an aging treatment keeps precipitates small enough to strengthen the part, without tuning a model for each alloy.
target:
- metric: Coarsening rate constant for a dilute precipitate ensemble, against the classic coarsening theory and a reference phase-field run
  goal: Error ≤ 5 %
- metric: Mean precipitate radius versus time at a fixed volume fraction, against measured aging data for one published alloy
  goal: Within 10 % over the aging time
- metric: Wall time for 10⁴ precipitates over 10⁴ time steps, one 64-core CPU node
  goal: ≤ 6 hours
compute: A CPU cluster node for each run. Most of the cells are empty bulk, so an adaptive grid cuts the work sharply compared with a uniform grid.
starting_points:
- name: MOOSE
  url: https://github.com/idaholab/moose
  note: A finite-element framework with phase-field modules and adaptive mesh refinement, a good base for a test case.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many strong alloys get their strength from tiny precipitates, which are small particles of a second phase inside the metal. During aging, the precipitates grow and then coarsen, with large ones taking material from small ones. Once they are too large, they stop strengthening the alloy, so the aging time must be chosen with care.

Phase-field models can follow these shapes and their coarsening, but a uniform grid spends most of its effort on empty bulk material between particles. The particles' boundaries need fine cells, and the rest does not.

The ask is a phase-field model with adaptive mesh refinement, which resolves the particle boundaries and coarsens the rest. It must reproduce classic coarsening theory for a dilute set of particles, and match the growth of precipitates in a published aging study.

## Why it matters

Alloy and heat-treatment engineers would use it on day one. They would set an aging temperature and time, simulate the precipitate size they will get, and decide whether the aging schedule keeps the particles small enough.

## The benchmark

Status: **needed**.

Reference data are the classic coarsening theory for a dilute precipitate set, which is an analytic result, and measured precipitate sizes from published aging studies of one alloy. Reference phase-field output on a uniform grid comes from the same code. The benchmark keepers hold back a held-out aging study that is not released.

The harness reports the coarsening rate error, the aging curve error on the held-out study, and the wall time on one 64-core CPU node.

## What exists today

Phase-field frameworks such as MOOSE and PRISMS-PF can model precipitate coarsening, and adaptive mesh refinement is available in MOOSE. Those tools are general and well tested, but a realistic precipitate case still needs a cluster and a careful setup for each alloy. Classic mean-field models are fast, but they cannot give shapes or interactions between particles.

## Where to start

Start with a single precipitate in a matrix and check the growth against the known radius-time law. Add adaptive refinement at the interface, and compare cell count and run time against a uniform grid. Then run a dilute ensemble and check the coarsening rate against theory. Finally fit the mobility and interface energy to one published aging study, and hold back a second study to test.

## What counts

Meeting the target needs the coarsening rate, the aging curve and the wall time together. Partial results are an adaptive run that matches the coarsening theory on a dilute ensemble, and a fit to one published aging curve.
