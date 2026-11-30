---
id: differentiable-particle-mesh-simulator
title: A differentiable particle-mesh simulator with gradients
short: A fast simulator written so that the answer can be traced back to the input settings, giving the slope of each statistic with respect to each cosmological parameter.
field: cosmology
tags:
- differentiable
- particle-mesh
- gradients
- gpu
- inference
difficulty: 49
benchmark: needed
status: open
reviewed: false
unlocks: Analysis codes could fit cosmological parameters with gradient methods, which needs far fewer simulations than sampling blindly.
target:
- metric: Gradient of the matter power spectrum with respect to the matter density, compared with finite differences from a reference code, at k below 0.3 (h/Mpc), measured on one H100 GPU
  goal: ≤ 2% relative error
- metric: Gradient cost relative to the forward run, one H100 GPU, 512³ particle box
  goal: ≤ 3 times the forward run
- metric: Power spectrum error vs a full N-body reference, k below 0.3 (h/Mpc), measured on one H100 GPU
  goal: ≤ 2%
compute: One GPU for development and test runs. Reference N-body runs are a separate, one-off cost.
starting_points:
- name: FastPM
  url: https://github.com/rainwoodman/fastpm
  note: A particle-mesh simulator whose structure suggests a route to a differentiable version.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A simulator takes cosmological parameters as input and returns statistics of the matter field. Standard codes only return the result. For parameter fitting, it is also useful to know how the result changes when a parameter changes. That slope is the gradient.

With a differentiable simulator, gradients come from the code itself, which is much cheaper than running extra simulations at slightly different parameters. Making a particle-mesh code differentiable requires that every step, including the Fourier transforms and the particle assignment, has a derivative that is correct and stable.

The ask: a differentiable particle-mesh simulator on GPUs that gives gradients of the power spectrum matching finite differences, at a cost close to the forward run.

## Why it matters

Analysis teams fitting cosmological models need many runs near the best fit. On day one, a team would use gradients from this simulator to find the best fit faster and check the answer with a few full runs.

## The benchmark

Status: **needed**.

Gradients are checked against finite differences from a validated code run on the same initial conditions, with seeds chosen after the simulator is frozen. The harness reports the gradient error at k below 0.3 h/Mpc, the cost ratio of the gradient to the forward run, and the power spectrum error against a full N-body reference, all on one H100 GPU.

## What exists today

Differentiable versions of particle-mesh codes have been built and used for parameter inference in research papers. Their gradients are usually checked on a few cases, and the cost of the gradient step is not always reported for large boxes. Full N-body codes are not differentiable, so inference with them relies on sampling or on emulators trained on many runs.

## Where to start

Start with a small particle-mesh code written in a framework that supports automatic differentiation. Check the forward power spectrum against a reference, then check the gradients against finite differences for each parameter. Watch the cost of the backward pass and keep memory use in check for large boxes. Once the small case passes, scale to 512³ and confirm the gradient error stays small.

## What counts

A solution meets the target when the gradient error, cost ratio and power spectrum lines are all met on one H100 GPU. Partial credit goes to a simulator that meets the gradient line on a small box, or one that meets the power spectrum line without gradients.
