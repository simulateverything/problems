---
id: blend-long-short-chain-relaxation-md
title: Simulation of relaxation in blends of long and short polymer chains
short: A simulation method that shows how short chains in a melt speed up the relaxation of long ones, and by how much.
field: soft-matter
tags:
- polymer blend
- bidisperse
- relaxation
- molecular dynamics
- entanglement
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Compounders could choose a short-chain fraction to get a target flow, and check it on a model before blending.
target:
- metric: Relaxation time of long chains in a bidisperse melt, against a long reference run, for three short-chain fractions
  goal: ≤ 20 % deviation
- metric: Viscosity of the blend, against the reference run at the same composition
  goal: ≤ 15 % deviation
- metric: Wall time for a blend of 10⁵ beads run to full relaxation, one H100 GPU
  goal: ≤ 12 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: Each blend needs several GPU-days to reach full relaxation. Validation covers a small set of compositions.
starting_points:
- name: HOOMD-blue
  url: https://github.com/glotzerlab/hoomd-blue
  note: A GPU engine for bead-spring blends, a good base for the reference runs.
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Standard reference code for bead-spring melts with mixed chain lengths.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A blend of long and short chains behaves differently from either pure melt. Short chains move quickly and loosen the tangles around the long ones, which speeds up their relaxation. This is called tube dilution. Blends are a common way to tune flow, so the effect matters for real plastics.

Simulating a blend is costly. The long chains need a long time to relax, and a short run misses the slowest step. The dilution effect also depends on the short-chain fraction in a non-linear way, which simple mixing rules do not capture.

The task is a simulation method that handles blends of long and short chains and reports the relaxation time and viscosity correctly. It must be validated against long reference runs and be fast enough to scan several compositions.

## Why it matters

Compounders blend short and long chains to tune flow and strength. On day one, a blend simulation lets them test a candidate composition before ordering the material.

## The benchmark

Status: **needed**.

The reference is long molecular dynamics runs of bidisperse bead-spring melts at several short-chain fractions, generated with a public code. The held-out part is a composition and chain-length pair the developers do not tune on. The harness compares long-chain relaxation time and blend viscosity against the reference, and measures wall time on one H100 GPU.

## What exists today

Simulations of bidisperse melts are published for several models, and they show tube dilution qualitatively. Quantitative agreement across compositions is less common, and most studies stop before the slowest relaxation is complete. Simple mixing rules are used in practice and miss the non-linear dependence.

## Where to start

Simulate a pure long-chain melt and reproduce its relaxation time. Then add short chains at a low fraction, and measure how the relaxation of the long chains changes. Compare with the reference at that fraction. Increase the fraction in steps, and keep the runs long enough to see the slowest relaxation. Finally, check a composition not used in tuning.

## What counts

A method meets the target if it passes the relaxation, viscosity and wall-time lines on held-out compositions. Partial credit goes to a method that matches the reference at a single short-chain fraction.
