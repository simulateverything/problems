---
id: dark-matter-fluid-gravity-coupling
title: Gravity that couples dark matter particles to a fluid
short: A gravity solver that treats dark matter as particles and a second, smooth component as a fluid on the same grid, with forces that stay consistent between them.
field: cosmology
tags:
- gravity
- fluid
- dark-matter
- hybrid
- neutrinos
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: Simulations of neutrino-like components could run alongside dark matter at the right cost, making mass-sum studies more realistic.
target:
- metric: Total matter power spectrum error vs a reference code with the same two components on the same initial conditions, k below 1 h/Mpc, measured on one 64-core CPU node
  goal: ≤ 1%
- metric: Momentum conservation over a 500-step run, vs the sum of forces on each component
  goal: ≤ 10⁻⁶ of total momentum
- metric: Wall time for a 1024³ particle and 512³ grid run, one H100 GPU
  goal: ≤ 6 h
compute: A GPU for the main runs and a reference code on a CPU cluster for comparison. The reference runs are the main cost.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most cosmological gravity codes treat all matter as particles. Some components are better described as a smooth fluid. Neutrinos move fast and do not clump strongly at small scales, and gas can be approximated as a fluid at large scales. Modelling both at once means the two must feel each other's gravity consistently.

The usual approach is a hybrid. Particles are moved by forces from the total density on a grid, and the fluid is evolved on the same grid. The hard part is making sure the forces, the mass sums and the momentum all agree at each step, so that no spurious drift builds up over a long run.

The ask: a gravity solver that couples particles and a fluid on the same grid, keeps momentum conserved to a set limit, and matches a reference for the total matter power spectrum.

## Why it matters

Teams fitting models with massive neutrinos need a clear picture of how the fluid part affects clustering. On day one, a group would run a set of boxes with different neutrino masses and compare their total matter spectra.

## The benchmark

Status: **needed**.

The reference is a code that runs the same two-component model on the same initial conditions on a CPU cluster. Test runs use seeds chosen after the solver is frozen. The harness measures the total matter power spectrum error below 1 h/Mpc, the momentum conservation over a 500-step run, and the wall time on one H100 GPU for the stated grid.

## What exists today

Several cosmology codes handle neutrinos as particles or as a linear fluid, and some include a two-component treatment. Fully nonlinear fluid components on the same grid are less common. Momentum conservation is typically checked in a few tests, and its drift over long runs is not always reported. Reference runs for two components are slow and few groups have them for comparison.

## Where to start

Start with a particle-only solver and add a fluid component that is linear at first, then check the total power spectrum against a reference. Make the fluid force use the same density as the particles, and test conservation over short runs. Move to a nonlinear fluid once the linear case passes. Measure momentum drift at each stage so that the source of any error is clear.

## What counts

A solution meets the target when all three lines are met on the stated hardware. Partial credit goes to a solver that meets the power spectrum line with a linear fluid, or one that meets the momentum line without the nonlinear component.
