---
id: fe-crystal-plasticity-grain-boundary-stress
title: Finite element crystal plasticity for grain boundary stress peaks
short: A finite element simulation of grains that captures the high stress spots at grain boundaries, where cracks often start.
field: mechanics
tags:
- crystal plasticity
- grain boundaries
- finite elements
- stress concentration
- polycrystal
difficulty: 42
benchmark: needed
status: open
reviewed: false
unlocks: Engineers could predict which grain boundaries carry the highest stress in a metal part, and use that to judge cracking risk.
target:
- metric: Peak stress at grain boundaries against high-resolution reference solutions on 15 held-out bicrystal and tricrystal geometries, relative error
  goal: ≤ 5 %
- metric: Wall time for a 500-grain polycrystal to 3 % strain, one 64-core CPU node
  goal: ≤ 24 h
- metric: 'Mesh convergence: change in peak stress from one mesh refinement to the next, on the held-out set'
  goal: ≤ 2 %
compute: Reference solutions need fine meshes on a CPU cluster, a few thousand core-hours in total. Production polycrystal runs take about a day on one node.
starting_points:
- name: FEniCS
  url: https://fenicsproject.org
  note: An open finite element framework that can be used to build the solver and run mesh convergence checks.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Where two grains meet, the grain boundary is a line or surface where the crystal orientation changes abruptly. Stress builds up there, because neighbouring grains slip differently and resist each other. These peaks decide where cracks start in many metals, so the boundary stress matters more than the average.

Finite element crystal plasticity can resolve these peaks, but it needs a fine mesh near each boundary. Such meshes are costly for polycrystals with hundreds of grains, and coarse meshes smooth the peaks away. Many studies therefore report averages only.

The task is a finite element crystal plasticity solver that predicts boundary stress peaks on a practical mesh. It must match high-resolution reference solutions for simple bicrystals and tricrystals, and then give converged peaks for a polycrystal with hundreds of grains.

## Why it matters

Materials engineers who study fatigue and cracking need the stress near grain boundaries to judge where damage starts. A faster solver would make boundary-level predictions practical for design studies.

## The benchmark

Status: **needed**.

Reference solutions come from high-resolution finite element runs on 15 bicrystal and tricrystal geometries with known orientations, which are not used in tuning. The reference is generated with a finer mesh than the solver uses, and it is fixed before the solver is run. The 15 geometries are kept as a blind set, generated after the solver is frozen.

The harness compares peak boundary stress with the reference, checks convergence under mesh refinement, and times a 500-grain run on a 64-core CPU node.

## What exists today

Finite element crystal plasticity is established for bicrystals and small polycrystals. Mesh-adaptive methods reduce cost, but they are usually tuned to one geometry. Full polycrystals with hundreds of grains are typically run on coarse meshes that underpredict boundary peaks.

## Where to start

Start with a bicrystal with two orientations and a known analytic or fine-mesh solution. Build a mesh that refines near the boundary, and check convergence of peak stress. Then move to tricrystals, and then to a small polycrystal. Compare each step with the reference set, and keep the held-out geometries for the final check.

## What counts

A solver that meets all three targets counts as a full solution. Partial credit is given for a solver that matches the reference peaks on bicrystals within the stated error, or that meets the mesh-convergence target on a polycrystal of at least 100 grains.
