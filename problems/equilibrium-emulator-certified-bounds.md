---
id: equilibrium-emulator-certified-bounds
title: Plasma equilibrium emulator with certified error bounds
short: A trained model that gives the shape and pressure of a tokamak plasma almost instantly, and says how far off it might be.
field: plasma
tags:
- emulator
- equilibrium
- tokamak
- error bounds
- machine learning
difficulty: 42
benchmark: needed
status: open
reviewed: false
unlocks: Scenario and control studies could check thousands of equilibria per hour, with a stated error on each one.
target:
- metric: Boundary and flux-surface error vs a free-boundary equilibrium reference, held-out shapes
  goal: ≤ 1% of minor radius, 95th percentile
- metric: Fraction of held-out points where the stated error bound holds
  goal: ≥ 99%
- metric: Evaluation time per equilibrium, one laptop CPU
  goal: ≤ 10 ms
compute: Generating the training set needs thousands of free-boundary equilibrium solves, each taking seconds to minutes on a CPU node. Training itself runs on one GPU in hours.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

An equilibrium describes where the magnetic surfaces of a tokamak plasma sit and how the pressure is spread across them. Control and scenario codes need an equilibrium at every step of a discharge, and the full solve is too slow to run that often.

A trained emulator can replace the solve. It takes the coil currents and plasma parameters, and returns the shape almost at once. The risk is that an emulator can be confidently wrong in regions it has not seen, which is dangerous in control.

This problem asks for an emulator of tokamak equilibrium that returns its own error bound on each answer, and that holds that bound on held-out cases. It must be accurate, fast, and honest about where it is not.

## Why it matters

Scenario and control teams need equilibria for many discharge designs and control gains. On day one, a team would run the emulator over a grid of planned shapes and flag the points where the stated bound is too large for a safe design.

## The benchmark

Status: **needed**.

Reference data are free-boundary equilibrium solutions on a public set of tokamak configurations and coil-current settings. A held-out set of configurations is generated with a fixed seed after the emulator is frozen, and each one is checked against a full free-boundary solve. The test includes shapes near the edge of the training range.

The harness reports boundary error, bound coverage and evaluation time on one laptop CPU.

## What exists today

Fast equilibrium solvers and reduced models are used in many tokamak control systems, and trained emulators have been reported for specific devices. Few emulators come with bounds that are checked on held-out cases across devices. Honest status: accurate fast solvers exist, but a trained emulator with validated, device-general error bounds is not standard.

## Where to start

Generate a training set of free-boundary equilibria over the operating range, using an open equilibrium code. Train a network that maps the inputs to the boundary and flux surfaces, and add a conformal or ensemble method for the bounds. Test on held-out shapes, including edge-of-range ones. Report the bound coverage as a function of distance from the training data.

## What counts

An emulator that meets the error and coverage targets on held-out shapes, and evaluates in ten milliseconds on a laptop CPU, meets the goal. Partial credit goes to an emulator that meets the error target without the bounds, or that covers a single device.
