---
id: thin-shell-remnant-evolution-emulator
title: Emulator for supernova remnant evolution in varied gas
short: A fast stand-in for full gas dynamics that predicts how a supernova remnant grows and fades in different surroundings.
field: astrophysics
tags:
- supernova-remnants
- emulator
- shock-dynamics
- interstellar-medium
- surrogate-model
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: Population models of the interstellar medium could track millions of remnants at once, each with a radius and shock speed set by its surroundings.
target:
- metric: Shock radius vs a 1D hydrodynamic reference across Sedov–Taylor and radiative phases, held-out cases
  goal: ≤ 2% error
- metric: Shock velocity at the end of the Sedov phase vs the same reference, relative error
  goal: ≤ 3%
- metric: Time to evolve one remnant over 10⁵ years, one laptop CPU
  goal: ≤ 0.01 s
compute: Generating training data takes a CPU cluster for a few days. Training and prediction run on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A supernova drives a shock into the surrounding gas. Early on, the blast wave expands adiabatically and its radius follows a known law. Later, the gas cools and the shell becomes thin and dense, and the law changes. Full one-dimensional hydrodynamic calculations capture both phases, but they must be repeated for each set of explosion energy and gas density. Population models need the radius and velocity for millions of remnants. An emulator can be trained on a set of hydrodynamic runs and then predict the evolution for new inputs. The task is to build one that matches the reference through both phases, including the transition, and to test it on held-out inputs.

## Why it matters

Models of how supernovae shape the interstellar medium, and of the feedback that heats gas and drives galactic winds, depend on remnant radii. An accurate emulator lets those models include the full population.

## The benchmark

Status: **needed**.

The reference is one-dimensional hydrodynamic simulations of remnant evolution with radiative cooling, for a grid of explosion energies and gas densities. Held-out inputs are chosen after the emulator is frozen, and include values outside the training range. The harness reports radius and velocity errors against the reference, including at the transition between phases, and the time for one remnant on one laptop CPU.

## What exists today

Analytic approximations for the Sedov phase and simple cooling phases are widely used, and they agree with simulations to a few percent in each phase. The transition between them is less accurate, and analytic forms do not capture variations in gas structure. Emulators for remnant evolution have been trained on specific grids.

## Where to start

Begin with the adiabatic phase alone, and check the radius against the known Sedov law. Add radiative cooling and fit the transition with a simple interpolation in time. Train the emulator on a small grid of explosion energy and density, and test it on points between them.

## What counts

Meeting the target means radius errors of 2% or less and shock velocity errors of 3% or less on held-out cases, with one remnant evolved in a hundredth of a second on a laptop CPU. Partial credit goes to an emulator that meets the target in the adiabatic phase only.
