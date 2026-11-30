---
id: gradient-flow-scale-setting
title: Gradient-flow scale setting across lattice ensembles
short: A tool that computes the gradient-flow scale on each lattice ensemble, so that lattice spacings can be compared across groups.
field: particle
tags:
- lattice-qcd
- gradient-flow
- scale-setting
- lattice-spacing
- analysis
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: Every ensemble would carry a lattice spacing that others can reproduce, so results from different groups could be combined directly.
target:
- metric: Value of t₀ and w₀ on the same configurations compared with a reference implementation, relative difference
  goal: ≤ 0.1%
- metric: Wall time to analyse 1000 configurations of a 64³ × 128 lattice on one 64-core CPU node
  goal: ≤ 2 h
- metric: Bit-level reproducibility of t₀ across two independent runs with the same input
  goal: Identical to 10⁻¹⁰
compute: Gradient flow on each configuration is a modest cost. The whole analysis runs on a CPU node or a single GPU.
starting_points:
- name: Grid
  url: https://github.com/paboyle/Grid
  note: Lattice framework with gradient flow routines to use as a reference.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Lattice simulations need a physical length scale to convert lattice units into femtometres. Scale setting does this by measuring a quantity on each ensemble and comparing it with a fixed reference value. The gradient flow, which smooths a gauge field along a fictitious time direction, gives scales that are less noisy than older methods and that can be computed on each configuration.

The method depends on details: the flow integrator, the step size, the observable and the way the result is averaged over configurations. Different groups have used slightly different versions, which makes lattice spacings hard to compare across papers.

The ask is a tool that takes gauge configurations and returns the flow scales with a fixed, documented procedure, and that matches an independent reference implementation on fresh configurations.

## Why it matters

Lattice spacings set the scale for every lattice result. Groups use the flow scale to convert their numbers and to extrapolate to the continuum limit. A shared procedure makes those conversions checkable.

## The benchmark

Status: **needed**.

The reference is an independent implementation of the flow scale, run on a set of public gauge configurations with known spacing. The held-out part is a set of fresh configurations generated after the tool is frozen, with different lattice spacings and volumes. The harness compares t₀ and w₀ with the reference, and checks reproducibility. Reference hardware is one 64-core CPU node.

## What exists today

The gradient-flow scales t₀ and w₀ are standard, and published values are used widely. Several codes implement the flow with the same basic integrator. Differences appear in step size, discretization and averaging. Few groups publish their full procedure as a tested, public tool, so independent checks are rare.

## Where to start

Implement the Wilson flow with a standard integrator, and check the energy density against published numbers for a test configuration. Then compute t₀ and w₀ with the stated choices and compare with an independent code, such as Grid, on a few configurations. Fix the step size rule and the averaging rule in advance, and report the sensitivity to each choice.

## What counts

The tool meets the target when t₀ and w₀ match the reference to the stated tolerance and the timing is met. Partial credit goes to correct values on one ensemble, and to a documented procedure with sensitivity tests.
