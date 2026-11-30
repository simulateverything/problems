---
id: fr-gravity-nonlinear-power-emulator
title: Nonlinear matter power emulator for f(R) gravity
short: A fast stand-in for the nonlinear clumping of matter in a modified-gravity model, learned from a set of full simulations.
field: cosmology
tags:
- modified-gravity
- f(r)
- emulator
- nonlinear
- matter-power
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Surveys could test f(R) gravity on small scales, where the signal is strongest, with the same speed they now use for standard cosmology.
target:
- metric: Max relative error in the nonlinear matter power spectrum (k ≤ 5 h/Mpc) against full N-body simulations of f(R) gravity, over a held-out set of models inside the prior, evaluated on one laptop CPU core
  goal: ≤ 2%
- metric: Evaluation time for one power spectrum, one laptop CPU core
  goal: ≤ 0.1 s
- metric: Max relative error of the same spectrum for models with parameters outside the training prior, against N-body runs
  goal: ≤ 5%
compute: Needs a training set of full f(R) simulations, which is a large GPU or cluster job, plus validation runs. A year or more for a strong team.
starting_points:
- name: hi_class
  url: https://github.com/miguelzuma/hi_class_public
  note: Linear-theory code that includes f(R) models, useful for the linear limit.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most cosmology assumes gravity follows Einstein's theory on all scales. Modified-gravity models such as f(R) add an extra force that can change how matter clumps. The change is largest in dense, nonlinear regions, where the standard prediction is hardest to make.

Full simulations of these models are expensive. Each one needs an extra equation to be solved on a grid, and the answer is needed at many scales and redshifts. Surveys that test gravity on small scales need thousands of such predictions to explore the model space.

The problem asks for an emulator that predicts the nonlinear matter power spectrum for f(R) gravity. It must reproduce full simulations to a stated accuracy across the prior, and it should say how far it can be trusted outside it.

## Why it matters

Teams analysing galaxy clustering and weak lensing to test gravity would use it on day one. They would scan f(R) parameters against survey data without running a simulation for each point.

## The benchmark

Status: **needed**.

Training data come from full N-body simulations of f(R) gravity, with the modified-gravity equation solved on a grid, using a fixed set of parameter values chosen before freezing. The held-out set is chosen by the benchmark keepers after freezing, with a few models at the edge of the prior and a few beyond it. The harness compares the power spectrum against the simulations over k ≤ 5 h/Mpc at each redshift. Evaluation time is measured on one laptop CPU core.

## What exists today

Full simulations of f(R) gravity are available in research codes, and hi_class gives the linear predictions. Several halo-model and fitting-formula approaches give nonlinear power for modified gravity, but they are calibrated on a limited set of simulations. Their accuracy is good at moderate nonlinearity and is less well tested for strong screening. A general emulator with a checked error over the full prior is not yet a standard tool.

## Where to start

Start with the linear power spectrum from hi_class as a baseline, and build the nonlinear correction as a ratio to the standard ΛCDM nonlinear spectrum. Train on a design of f(R) simulations that samples the amplitude and the screening scale. Model the ratio with a smooth function of k, redshift and model parameters. Check the emulator on held-out simulations, and widen its error where the training is sparse.

## What counts

Meets the target if all three lines pass on the held-out set. Partial credit for an emulator accurate over part of k, or for accuracy inside the prior with the outside-prior line missed.
