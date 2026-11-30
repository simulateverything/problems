---
id: gpu-hmc-integrator-autotuning
title: Autotuned GPU HMC integrator for Wilson-fermion ensembles
short: A molecular dynamics integrator that tunes its own step sizes on the fly, so that lattice gauge ensembles decorrelate faster on GPUs.
field: particle
tags:
- lattice-qcd
- hybrid-monte-carlo
- integrator
- gpu
- autotuning
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Ensemble generation would need less GPU time per independent configuration, and production groups could reach finer lattices within the same allocation.
target:
- metric: Integrated autocorrelation time of the plaquette, relative to a standard leapfrog-based HMC on the same 2+1-flavour Wilson-fermion ensemble, one 8-GPU node
  goal: ≥ 1.5× shorter
- metric: Acceptance rate at the stated trajectory length, compared with the reference run
  goal: ≥ 0.8
- metric: Energy violation and reversibility error for the stated step size, compared with the reference integrator
  goal: ≤ reference value
compute: Tuning needs short test runs on a few ensembles, then production runs. Most cost is in fermion force evaluations.
starting_points:
- name: QUDA
  url: https://github.com/lattice/quda
  note: GPU solver library commonly paired with HMC codes for fermion forces.
- name: Grid
  url: https://github.com/paboyle/Grid
  note: Lattice HMC framework with several integrator choices to compare against.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Hybrid Monte Carlo generates lattice gauge configurations by simulating a fictitious classical system. Each trajectory integrates the equations of motion, and then a Metropolis test corrects any error. The integrator's step sizes control the cost and the acceptance rate. Large steps are cheap but lower the acceptance, and small steps waste compute on fermion forces.

In production, step sizes and trajectory lengths are chosen by hand, often by a few test runs, and they can drift as the quark mass or the lattice spacing changes. Mass preconditioning and multiple time scales help, but their settings are sensitive.

The ask is an integrator that chooses its step sizes during the run, using measured acceptance and force statistics, and that gives shorter autocorrelation times for the plaquette than a standard tuned leapfrog on the same ensemble, with the same exactness.

## Why it matters

Ensemble generation is the largest single use of lattice computing time. Any reduction in the cost of an independent configuration translates directly into finer lattices and more statistics for the hadron calculations that depend on them.

## The benchmark

Status: **needed**.

The benchmark uses 2+1-flavour Wilson-fermion ensembles at a stated lattice spacing, with the same action, quark masses and random seeds across runs. Held-out settings are a new quark mass and volume chosen after the integrator is frozen. The harness runs the standard tuned HMC as reference and compares autocorrelation times, acceptance and energy violation. Reference hardware is one 8-GPU node.

## What exists today

Leapfrog and Omelyan-type integrators with mass preconditioning and multiple time scales are standard in production. Tuned versions can be fast, but their settings are chosen by hand for each ensemble. Adaptive schemes have been explored in small studies, and some codes include simple automatic step tuning. A general, validated autotuned integrator across quark masses and volumes is not yet established.

## Where to start

Reproduce the reference HMC on a small Wilson-fermion ensemble first, and measure the autocorrelation time of the plaquette. Then add step-size adaptation driven by measured acceptance and reversibility checks, with a fixed rule that never breaks exactness. Test on two quark masses and two volumes, and report the tuning cost separately from production cost.

## What counts

The integrator meets the target if its autocorrelation gain holds on the held-out ensemble, with acceptance above the stated level. Partial credit goes to a correct, stable integrator with a gain on the training ensemble, and to a tuning rule that predicts good step sizes without manual input.
