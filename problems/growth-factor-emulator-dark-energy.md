---
id: growth-factor-emulator-dark-energy
title: Growth factor emulator for dark energy equation-of-state models
short: A small, fast formula that gives the linear growth of structure for a family of dark energy models, checked against full numerical solutions.
field: cosmology
tags:
- growth-factor
- dark-energy
- emulator
- linear-growth
- equation-of-state
difficulty: 18
benchmark: needed
status: open
reviewed: false
unlocks: Forecasts and sampling chains that need the growth rate many times could drop their cost to almost nothing for dark energy models.
target:
- metric: Max relative error of the linear growth factor and growth rate from z = 10 to 0 against a high-precision ODE solution, over a grid of w0 and wa values inside the prior
  goal: ≤ 0.01%
- metric: Evaluation time for the growth factor at 100 redshifts, one laptop CPU core
  goal: ≤ 0.1 ms
- metric: Max relative error for w0 and wa values 20% beyond the prior edges, against the ODE solution
  goal: ≤ 0.1%
compute: A laptop CPU. A few weeks of work, including a training set of several thousand ODE solutions.
starting_points:
- name: CLASS
  url: https://github.com/lesgourg/class_public
  note: Supplies a high-precision reference for the growth factor in these models.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The growth factor measures how fast small density ripples in the universe grow with time. It is one of the most used quantities in cosmology, because it sets how strongly galaxy clustering and weak lensing change with redshift. For dark energy models with a changing equation of state, the growth factor is usually found by solving an ODE.

Solving the ODE is quick for one model, but a survey analysis needs the growth factor at many redshifts and across many parameter values, in sampling chains that run for hours. Each call adds up.

The problem asks for an emulator that returns the growth factor and growth rate for a family of dark energy models, accurate to the level of the survey measurements, with an honest error estimate near the edges of the prior.

## Why it matters

Survey analysts and forecasters use the growth rate in almost every calculation. A fast, accurate emulator lets them include dark energy model variations without slowing down their codes.

## The benchmark

Status: **needed**.

Reference values come from a high-precision ODE solution of the growth equation for each model, on a training grid drawn before freezing. The held-out set is a further grid from the same prior, plus a set drawn by the benchmark keepers after freezing, reaching 20% beyond the prior edges. The harness compares the growth factor and growth rate over z = 10 to 0. Evaluation time is measured on one laptop CPU core.

## What exists today

Common fitting formulas for the growth rate work well for ΛCDM and simple extensions, and they are accurate at the percent level or better in those cases. For a changing equation of state, the standard fits are less accurate and depend on the parameter range. Solving the ODE is accurate but takes more time per call. A general emulator with a tested error over the whole family is not yet standard.

## Where to start

Start with the ΛCDM growth factor and its known fits as a baseline. Solve the ODE for a grid of w0 and wa values, and fit the growth factor as a smooth function of the parameters and redshift. Check the fit on held-out points, and build the error band from the residuals. Test the edges of the prior explicitly.

## What counts

Meets the target if all three lines pass. Partial credit for accuracy inside the prior with the edge line missed, or for speed met with error up to 0.1% over part of the prior.
