---
id: differentiable-capsule-design-adjoint
title: Gradient-based capsule design using a one-dimensional code
short: A tool that adjusts the shell and drive of a fusion capsule using gradients, so the best design is found in fewer runs than a blind search.
field: plasma
tags:
- inertial fusion
- design optimization
- adjoint
- automatic differentiation
- capsule
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Capsule designers could search shell and drive parameters together, with each run guided by the gradient of predicted yield.
target:
- metric: Predicted yield of the optimized capsule vs a grid-search optimum, benchmark design problems
  goal: Within 5%
- metric: Number of one-dimensional simulations needed to reach the optimum, benchmark problems
  goal: ≤ 1/5 of grid search
- metric: Gradient check vs finite differences on the benchmark problems, relative error
  goal: ≤ 10⁻³
compute: Each gradient costs a few simulations, so an optimization is a few hundred one-dimensional runs. A laptop or one GPU is enough.
starting_points:
- name: JAX
  url: https://github.com/jax-ml/jax
  note: Automatic differentiation for array code, useful for building a differentiable simulator.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Designing a fusion capsule means choosing many numbers: the thickness of each shell layer, the material, and the shape of the laser drive. The outcome depends on all of them, and each one-dimensional simulation takes seconds. A blind search over many values is slow, and it wastes runs on regions that cannot help.

If the simulation is differentiable, the gradient of the predicted yield with respect to every design number can be computed for a cost of a few runs. An optimizer can then move straight towards better designs. The difficulty is that implosions have shocks and sharp fronts, where gradients can be noisy or misleading.

This problem asks for a gradient-based design tool for capsules, built on a one-dimensional simulation. It must find designs with the same yield as a fine grid search, using a fraction of the runs, and its gradients must match finite differences.

## Why it matters

Capsule designers need to explore many shell and drive choices before each campaign. On day one, a team would set up the design problem for a new shell material and get a candidate design overnight, which they then check with a full code.

## The benchmark

Status: **needed**.

Reference data are optima found by dense grid searches on a public set of one-dimensional capsule design problems, plus finite-difference gradients. A held-out set of design problems is generated with a fixed seed after the tool is frozen, and each optimum is checked against a grid search at the same resolution. The harness counts simulations used.

The harness reports yield error, simulation count and gradient error on one laptop CPU or one GPU.

## What exists today

Capsule design is often done by grid search or by expert adjustment with one-dimensional codes. Gradient-based optimization is used in some research settings, but many codes are not differentiable, and their shocks make gradients unreliable. Honest status: the design problem is well defined, but an open, differentiable capsule design tool that handles shocks reliably is not standard.

## Where to start

Write a one-dimensional hydrodynamic model in a differentiable framework, and check its gradients against finite differences on smooth cases. Add a smoothing or a shock-aware treatment for the gradients, and test on the benchmark problems. Use a multi-start optimizer to avoid local optima, and compare the best design with the grid search. Publish the design problems and their optima.

## What counts

A tool that meets the yield, simulation-count and gradient targets on held-out design problems meets the goal. Partial credit goes to a tool that meets the yield target on the public problems but not the held-out ones, or that meets the gradient target on smooth cases only.
