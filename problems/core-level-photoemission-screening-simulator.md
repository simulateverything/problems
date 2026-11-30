---
id: core-level-photoemission-screening-simulator
title: A simulator of core-level photoemission with screening in metals
short: A simulator that predicts core-level photoemission lineshapes in metals, where the electrons around the core hole rearrange and change the peak shape.
field: quantum-matter
tags:
- core level
- photoemission
- screening
- lineshape
- metals
difficulty: 52
benchmark: needed
status: open
reviewed: false
unlocks: Core-level data could be used to read screening strength and correlation in metals, with the lineshape checked against a model.
target:
- metric: Core-level lineshape vs exact diagonalization of a small cluster with a core hole, relative error in the peak shape
  goal: ≤ 3 %
- metric: Asymmetry parameter vs a converged reference for a metal model, absolute error
  goal: ≤ 0.02
- metric: Wall time for one lineshape with 200 energy points, one 64-core CPU node
  goal: ≤ 1 h
compute: Exact diagonalization or Green's function calculations for a core hole in a small cluster, then a broadening step. A CPU node is enough.
starting_points:
- name: TRIQS
  url: https://triqs.github.io/
  note: Open many-body toolkit with Green's function tools that a core-level calculation can use.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When X-rays knock out a core electron from a metal, the hole it leaves behind pulls the surrounding conduction electrons towards it. That screening changes the shape of the core-level peak, making it asymmetric and sometimes giving satellite features. The lineshape carries information about how strongly the electrons respond.

Modelling this needs a many-body calculation with a core hole, and the response of the conduction electrons to it. Simple models can give the asymmetry, but they often miss the satellites and the dependence on the strength of the interactions.

The task is a simulator that takes a metal model with a core hole, computes the core-level lineshape, and gives its asymmetry and satellites. It should agree with exact cluster results and with a converged reference for a metal model.

## Why it matters

Surface and materials scientists use core-level photoemission to measure the chemistry and screening of metals. A simulator would tell them which model reproduces their measured lineshape, and what it implies about the electrons.

## The benchmark

Status: **needed**.

Reference data come from exact diagonalization of a small cluster with a core hole, and from a converged reference for a metal model. The benchmark uses model parameters fixed after the simulator is frozen, and a second set held back for the final check. The harness reports the lineshape error on the cluster, the asymmetry parameter error, and the run time for one lineshape on one reference node.

## What exists today

Core-level calculations with simple screening models are standard and fast. Many-body treatments for correlated metals exist for some models, but their handling of satellites and of the core hole varies. Benchmarked comparisons across methods are limited.

## Where to start

- Compute the core-level lineshape for a small cluster with a core hole, and check against exact diagonalization.
- Add a simple screening model, and compare the asymmetry with the cluster result.
- Extend to a metal model with a converged reference.
- Report how the satellites change with interaction strength.

## What counts

Meeting the cluster lineshape and asymmetry targets on the held-out parameters earns full credit. A simulator that matches the cluster lineshape earns partial credit.
