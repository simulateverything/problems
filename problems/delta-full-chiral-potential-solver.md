---
id: delta-full-chiral-potential-solver
title: Delta-full chiral potential with a fast partial-wave solver
short: A nuclear force model that includes the delta resonance, plus a solver fast enough for many-body fits.
field: nuclear
tags:
- delta-resonance
- chiral-eft
- partial-waves
- nuclear-forces
- solver
difficulty: 62
benchmark: needed
status: open
reviewed: false
unlocks: Fits and predictions that depend on the delta resonance, such as those for heavier nuclei and dense matter, could use one consistent model instead of a patchwork.
target:
- metric: Phase shifts up to 200 MeV lab energy vs. a published delta-full analysis, same potential
  goal: Within 1° for ≥ 90% of points
- metric: Wall time for one partial-wave evaluation on a grid of 100 energies, one 64-core CPU node
  goal: ≤ 10 min
- metric: 'Test: reproduces the published delta-full nucleon-nucleon χ² per data point to three significant figures'
  goal: Pass
compute: Partial-wave integrals over many energies and angles, on a CPU node. Needs a published delta-full potential definition and the public scattering data.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Chiral effective field theory describes nuclear forces using pions and nucleons as its main degrees of freedom. The delta resonance is a heavier excited state of the nucleon. In some versions of the theory it is included explicitly. Including it improves the description of some observables, but it adds terms and constants and makes each evaluation more costly. Most calculations use versions without the delta, or treat its effects in a simplified way. The problem asks for an open implementation of a delta-full chiral potential, with a partial-wave solver fast enough for many-body fits. The solver should match a published analysis and state clearly where the delta terms matter.

## Why it matters

Groups that build nuclear forces and compare theory variants would use it to test whether the delta changes their predictions. On day one, a user computes phase shifts for a delta-full potential and compares them with a published analysis.

## The benchmark

Status: **needed**.

Reference values are published phase shifts and χ² values for a delta-full potential, along with the public nucleon-nucleon scattering data. The benchmark fixes the potential definition and energy grid before the freeze. A held-out set of energies and partial waves, chosen by the benchmark keepers after the freeze, is used for the final check. The harness reports phase-shift differences, the χ² per point, and timing on one 64-core CPU node.

## What exists today

Delta-full chiral potentials have been published by several groups. They reproduce the scattering data well, with fits comparable to those of versions without the delta. Their solvers are usually research codes with limited documentation. The delta terms make many-body inputs harder to build, so most ab initio studies still use delta-less forces. No open solver is standard for delta-full potentials across codes.

## Where to start

Start by implementing the leading delta-full contributions in the lowest partial waves, and check them against a published phase-shift table. Use a Gauss quadrature grid for the energy integrals, and check convergence in the grid size. Add the higher partial waves, timing each step. Then fit the delta-related constants with the same partial-wave analysis used for delta-less forces, and compare. Report which observables change when the delta is switched on.

## What counts

The target is met when phase shifts agree within 1° for at least 90% of the held-out points, the grid run fits the time limit, and the χ² reproduces. Partial credit goes to correct phase shifts for the lowest partial waves, with the convergence documented.
