---
id: realizable-reynolds-stress-unstructured
title: A Reynolds-stress solver that stays physically valid on any mesh
short: A way to solve full turbulence-stress equations on irregular meshes without producing physically impossible values.
field: fluids
tags:
- reynolds-stress
- realizability
- rans
- turbulence
- unstructured-mesh
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Engineers could run full Reynolds-stress models on complex geometries with confidence that the solver will not crash or quietly clip the physics.
target:
- metric: Mean velocity and Reynolds shear stress behind a backward-facing step, against a classic measured dataset
  goal: ≤ 10% error in reattachment length
- metric: Number of cells with stress values that break realizability (negative energy or invalid stress eigenvalues) during the run, on a set of unstructured meshes
  goal: 0 cells, at every time step
- metric: Wall time for a steady 2D duct case of 10^6 cells, one 16-core CPU node
  goal: ≤ 2 h
compute: A few months of engineering on one 16-core CPU node. Each test case is a steady or short transient run on a 2D or 3D mesh.
starting_points:
- name: OpenFOAM
  url: https://www.openfoam.com
  note: Includes Reynolds-stress transport models, so it is a practical place to test a robust formulation.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A Reynolds-stress model follows each component of the averaged turbulence stress with its own transport equation. It is more faithful than the simpler two-equation models for flows with strong curvature, swirl or secondary motion. In exchange, it has more ways to go wrong.

The main hazard is realizability. The six stress components must form a physically valid tensor, with positive energy and non-negative stress eigenvalues. On a clean structured mesh with small time steps, a good solver keeps this true. On irregular, stretched meshes, or with large steps, the numerical scheme can push the tensor outside the valid set. Many codes then clip the values, which stops the crash but changes the answer in ways that are hard to see.

The task is to build a Reynolds-stress solver that keeps every cell realizable by construction, on unstructured meshes, without ad hoc clipping that alters the physics.

## Why it matters

Aerodynamics and turbomachinery teams use Reynolds-stress models when two-equation models miss secondary flows. A solver that never breaks realizability lets them trust those runs without manually checking each mesh.

## The benchmark

Status: **needed**.

Reference data come from a classic measured backward-facing step experiment and from a set of published DNS duct cases. A set of unstructured meshes, and two duct Reynolds numbers, are held out. Those cases are run by the benchmark keepers after the code is frozen. The harness counts realizability violations at every step and reports reattachment and profile error. Speed is measured on one 16-core CPU node.

## What exists today

Full Reynolds-stress transport models are available in OpenFOAM and other open codes. On unstructured meshes they often need heavy under-relaxation and can produce non-realizable stresses that stop a run. Clipping prevents the crash but changes the answer. A mesh-independent, clip-free treatment is not standard.

## Where to start

Start from an existing Reynolds-stress model in OpenFOAM and log every realizability violation on the backward-facing step. Test a bounded formulation of the stress equations, for example one that solves for a scaled tensor or uses a limiter derived from the realizable set, and check that the mean-flow answer does not depend on the chosen limiter. Then test on skewed meshes.

## What counts

Zero realizability violations on the hidden meshes, together with the reattachment target, counts as full success. Partial credit goes to a solver that is clip-free on structured meshes, or one that keeps the step case stable on skewed meshes.
