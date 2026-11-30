---
id: differentiable-ab-initio-sensitivity-pipeline
title: Differentiable pipeline for ab initio sensitivity analysis
short: A pipeline that shows how strongly each force parameter affects a nuclear prediction, using exact derivatives.
field: nuclear
tags:
- sensitivity-analysis
- automatic-differentiation
- ab-initio
- uncertainty
- nuclear-forces
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could see at once which parameters control a prediction, and aim new measurements or fits at those parameters.
target:
- metric: Derivative of ground-state energy w.r.t. a force parameter vs. finite-difference reference, light and medium nuclei
  goal: ≤ 1% relative
- metric: Cost of a full gradient with respect to 20 parameters, one 64-core CPU node, in multiples of one energy evaluation
  goal: ≤ 3 ×
- metric: 'Test: sensitivity rankings reproduced across two independent code versions on the benchmark set'
  goal: Pass
compute: Repeated energy evaluations with derivative information, on a CPU node. Needs a working ab initio solver that can be differentiated or wrapped.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Ab initio predictions depend on many inputs, including the strength of each force term and the choice of model space. Users often want to know which inputs matter most. The usual way to find out is to rerun the solver with small changes and measure how the result moves. That is slow when there are many parameters. Automatic differentiation computes exact derivatives through the solver, at a cost close to one extra run. The problem asks for a pipeline that wraps an ab initio solver, returns derivatives of energies and other observables with respect to force parameters, and checks them against finite differences. It should also give a ranked list of the parameters that drive the uncertainty of a chosen prediction.

## Why it matters

Groups that calibrate interactions would use the ranking to choose which data to fit and which measurements to make. On day one, a user runs the pipeline on one nucleus and gets a ranked list of the parameters that drive the prediction.

## The benchmark

Status: **needed**.

Reference derivatives come from finite-difference runs of the same solver with small steps, and from an independent code where one exists. The benchmark fixes a set of nuclei and parameters before the freeze. A held-out set of parameters and nuclei, chosen by the benchmark keepers after the freeze, is used for the final score. The harness checks the derivatives against the reference, times one gradient on a 64-core CPU node, and compares rankings between code versions.

## What exists today

Automatic differentiation is common in machine learning and has been applied to some nuclear models, mostly density functional and few-body codes. For full ab initio many-body solvers it is harder, because the codes are large, often written in older languages, and built around iterative steps. Most groups still rely on finite differences or linear response estimates. Those are accurate for small changes but need many runs. No widely used open pipeline gives ranked sensitivities for ab initio calculations.

## Where to start

Choose a small ab initio solver, such as a two-body model-space code, and wrap it in an automatic differentiation library. Check the energy derivatives against finite differences for several parameters. Then handle the iterative solver, either by differentiating through the iterations or by using implicit differentiation at convergence. Build the ranking step on top, and test it on a known case where the sensitive parameter is obvious. Only then move to a larger solver.

## What counts

The target is met when derivatives agree with the reference within 1% on the benchmark, the gradient cost is within three energy evaluations, and the rankings reproduce across two code versions. Partial credit goes to correct derivatives for a simple model, or to a pipeline that gives correct rankings for light nuclei only.
