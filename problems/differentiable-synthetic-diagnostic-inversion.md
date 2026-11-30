---
id: differentiable-synthetic-diagnostic-inversion
title: Differentiable synthetic diagnostics for profile inversion
short: A synthetic diagnostic written so that its outputs have gradients, letting a solver infer plasma profiles from measured signals in one fast pass.
field: plasma
tags:
- synthetic diagnostic
- inverse problem
- automatic differentiation
- tomography
- profiles
difficulty: 52
benchmark: needed
status: open
reviewed: false
unlocks: Profiles could be inferred from raw signals with uncertainty, in the same step that checks the model against the instrument.
target:
- metric: Recovered emissivity or density profiles vs known truth on held-out synthetic cases
  goal: Within 5% RMS
- metric: Gradient check of the synthetic signals vs finite differences on benchmark cases, relative error
  goal: ≤ 10⁻³
- metric: Wall time for one inversion of a multi-channel dataset, one H100 GPU
  goal: ≤ 2 min
compute: Each inversion evaluates the synthetic diagnostic many times, but each evaluation is cheap. One dataset takes minutes on one GPU.
starting_points:
- name: JAX
  url: https://github.com/jax-ml/jax
  note: Automatic differentiation for array code, the natural base for a differentiable diagnostic.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Inferring a plasma profile from a diagnostic means running the diagnostic model backwards. The profile produces the signal, and the solver must find the profile that best explains what was measured. This is an inverse problem, and it is often solved with slow, hand-tuned iterations.

If the synthetic diagnostic is differentiable, a gradient-based solver can find the profile directly, and it can report how well each part of the profile is constrained. Most diagnostic codes are not written that way, and their non-smooth steps stop gradients from working.

This problem asks for a differentiable synthetic diagnostic for a standard tomographic or line-integrated measurement. It must recover known profiles from synthetic data within the stated error, and its gradients must match finite differences.

## Why it matters

Profile analysis teams invert diagnostic data on every shot. On day one, a team would run the inversion on a set of measured discharges and see how much of the profile the data actually constrain.

## The benchmark

Status: **needed**.

Reference data are synthetic signals generated from known profiles on public machine geometries, with a fixed noise model, and finite-difference gradients from the same forward model. A held-out set of profiles is generated with a fixed seed after the code is frozen, and each inversion is checked against the known truth.

The harness reports profile error, gradient error and wall time on one H100 GPU.

## What exists today

Tomographic and profile inversions are routinely done with regularized solvers, and many diagnostic models are not differentiable. Some groups have built differentiable forward models for specific diagnostics. Honest status: the inverse methods are well known, but a general differentiable diagnostic with checked gradients across instruments is not standard.

## Where to start

Write a differentiable line-integral forward model for a simple tomographic array in JAX, and check its gradients against finite differences. Add a regularized inversion with a Bayesian or Tikhonov prior, then test on held-out profiles with known truth. Report which profile regions are poorly constrained by the data.

## What counts

A diagnostic model that meets the profile and gradient targets on held-out cases, and inverts a dataset in two minutes on one GPU, meets the goal. Partial credit goes to a model that recovers profiles with a simple array but not with the full diagnostic set.
