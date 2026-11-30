---
id: gpu-nonlinear-extended-mhd-edge-instabilities
title: GPU nonlinear extended MHD code for edge instabilities
short: A graphics-chip version of the fluid model that simulates the large edge bursts in high-confinement tokamak plasmas as they grow and crash.
field: plasma
tags:
- extended mhd
- edge instability
- gpu
- nonlinear
- tokamak
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Burst sizes and wall loads could be simulated for a candidate design, so the edge is checked on the same footing as the core.
target:
- metric: Growth rate and crash energy of a benchmark edge instability vs JOREK on the reference case, relative difference
  goal: ≤ 10 %
- metric: Energy released in the crash vs the reference, held-out case, relative difference
  goal: ≤ 20 %
- metric: Wall time for one nonlinear crash simulation to the end of the burst, one 8-GPU node
  goal: ≤ 3 days
compute: Several thousand GPU-hours for development and the reference set. Reference nonlinear runs from an established code require cluster time.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

High-confinement tokamak plasmas have a steep pressure edge. Instabilities there grow and then crash, releasing energy onto the wall in a short burst. The size of each burst sets how fast the wall erodes, and it depends on the shape, the pressure and the way the instability crashes.

Simulating a crash needs an extended MHD model, which combines the fluid motion of the plasma with the magnetic field and some kinetic effects. The equations are stiff, with very different time scales, and the crash itself is nonlinear. Established codes can do it, but they need large clusters and long runs.

The problem asks for a GPU extended MHD code that reproduces the growth and crash of a benchmark edge instability, and the energy it releases, as an established code does.

## Why it matters

Plasma edge theorists and divertor designers need the crash energy to estimate wall loads. On day one, a team could simulate a candidate discharge's burst and see whether the wall load is within limits.

## The benchmark

Status: **needed**.

The reference is a published nonlinear run of an edge instability in an established extended MHD code, with the growth rate and crash energy. A second case with different parameters is generated after the code is frozen and held out. The harness compares growth rates and crash energies on both cases, and times one crash simulation on one 8-GPU node.

## What exists today

JOREK and M3D-C1 are established extended MHD codes that simulate edge instabilities and crashes, and they have been compared on several cases. GPU versions exist in parts of these codes. Long, fully resolved crash runs remain expensive, and the crash energy depends on numerical details and on the closure used for the edge physics.

## Where to start

Start with the linear growth of the benchmark instability and match its rate. Then run the nonlinear crash on a coarse grid and check the energy release as the grid refines. Profile the implicit solve, which usually dominates. Test each physics closure separately against the reference. Report the crash energy with its convergence study, not only one number.

## What counts

A code that meets the growth, crash energy and timing targets on the held-out case meets the problem. Partial credit goes to a code that matches the linear growth on the benchmark only, or one that reproduces the crash shape but not its energy.
