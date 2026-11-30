---
id: automatic-adjoint-variational-assimilation
title: Automatic adjoints for a variational data assimilation system
short: Generate the backward-running model code automatically, so a variational analysis can be run for new models without hand-written adjoints.
field: climate
tags:
- 4d-var
- adjoint
- automatic differentiation
- data assimilation
- variational
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: A new model could get a working variational analysis in weeks, rather than the years that hand-written adjoints take.
target:
- metric: Gradient of the objective function vs finite-difference checks, relative error, on 1000 random directions, one H100 GPU
  goal: ≤ 10⁻⁶
- metric: Analysis increments vs the hand-written adjoint reference, same observations, relative RMS difference
  goal: ≤ 1%
- metric: Cost of one gradient vs one forward model run, one H100 GPU
  goal: ≤ 4× the forward run
compute: Development on a workstation. Tests need a few GPU-days for a regional model.
starting_points:
- name: JAX
  url: https://github.com/google/jax
  note: A library with automatic differentiation for array code, one route to generating adjoints.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Four-dimensional variational assimilation finds the initial state that best fits observations over a time window. It needs the gradient of the fit with respect to the state, and that gradient is computed by a backward-running copy of the forecast model, called the adjoint. Writing and maintaining adjoint code is a large job, and it has to be redone when the model changes.

Automatic differentiation tools can generate adjoints from the forward code. They work well on simple code, but weather models use complex physics, branches, and parallel communication, which can break the generated code or make it slow.

This problem asks for an automatic way to build the adjoint of a forecast model, checked against hand-written adjoints and finite differences, with a cost close to a forward run.

## Why it matters

Variational assimilation is central at many forecast centres. Automatic adjoints would let smaller teams and new models use it, and would cut the time spent keeping adjoint code in step with the forward model.

## The benchmark

Status: **needed**.

Gradients are checked against finite differences, computed on random directions held out by the benchmark keepers. The reference analysis is from a hand-written adjoint of the same model, run on the same observations and window. Test cases include a regional model, and a held-out case is generated after the code is frozen.

The harness reports the relative gradient error, the analysis increment difference with the reference, and the cost of one gradient compared with a forward run on one H100 GPU.

## What exists today

Hand-written adjoints are used at the major forecast centres. Automatic differentiation tools exist for array codes and some Fortran, and have been used on small models. Applying them to a full atmosphere model, with its physics and parallel communication, while keeping the gradient accurate and the cost low, is hard and not widely shown.

## Where to start

Begin with a small shallow-water model. Check the generated gradient against finite differences on random directions. Add one physics package at a time, and check each. Measure the cost ratio at every step. Keep the hand-written adjoint as the reference for the analysis increment test.

## What counts

Meeting all three targets is a full solution. A generated adjoint that passes the gradient checks but is more than four times the cost of a forward run earns partial credit for the accuracy targets.
