---
id: generalized-parton-distribution-neural-fit
title: Neural-network extraction of generalized parton distributions
short: A fit that recovers the three-dimensional structure of the proton from exclusive scattering data, which is far less constrained than ordinary PDFs.
field: particle
tags:
- generalized-parton-distributions
- deeply-virtual-compton
- neural-networks
- proton-structure
- inverse-problem
difficulty: 85
benchmark: needed
status: open
reviewed: false
unlocks: Physicists could map how quarks are distributed across the proton's transverse plane, a question that current data only partly answer.
target:
- metric: Recovered GPD at a stated kinematic point on synthetic deeply virtual Compton scattering data with known model, relative error on the average over the range
  goal: ≤ 10%
- metric: Agreement with withheld experimental cross sections, χ² per point, against a reference parametrization
  goal: ≤ 1.2× reference
- metric: Wall time for one full fit on one H100 GPU
  goal: ≤ 24 h
compute: Fits need many evaluations of theory cross sections at each kinematic point, and training is on GPUs.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Generalized parton distributions, or GPDs, extend ordinary PDFs to include the momentum transfer to the proton and the change in the quark's longitudinal momentum. They encode the spatial and momentum structure of the proton together, and they are accessed in exclusive processes such as deeply virtual Compton scattering. Each measurement samples a small part of the GPD's three-dimensional space, so the inverse problem is badly constrained.

Fits use parametrizations with many free parameters, and the cross sections involve convolution integrals that are hard to evaluate and that have singularities at some kinematics. Model dependence is large, and the uncertainties are hard to quantify without strong assumptions.

The ask is a neural or other flexible fit that recovers GPDs from exclusive data, with uncertainties that include the model choice, and that passes a test on synthetic data with a known answer.

## Why it matters

GPDs connect to the spatial distribution of quarks and to the proton's angular momentum. Experiments at electron facilities collect these data, and theorists need a tool that turns the measurements into a usable map of the proton.

## The benchmark

Status: **needed**.

Synthetic deeply virtual Compton scattering data are generated from known GPD models, with kinematics and errors matching a published experiment. The held-out part is a set of experimental cross sections published after the fit method is frozen. The harness measures the recovered GPDs against the known model and the χ² on the withheld data. Reference hardware is one H100 GPU.

## What exists today

Model-based GPD analyses are common, and several groups use neural parametrizations with uncertainty. Public frameworks compute the cross sections. Fits to real data still rely heavily on the parametrization, and the recovered GPDs carry large uncertainties. Inverse problems of this kind are not well solved in general.

## Where to start

Set up the forward problem first: compute deeply virtual Compton scattering cross sections from a known GPD model, and check them against a public framework. Build a flexible fit on synthetic data with a known answer. Measure how the uncertainty grows with the kinematic range, and test the parametrization dependence. Then move to a published data set.

## What counts

The fit meets the target if it recovers the synthetic GPD within the stated error and reproduces the held-out cross sections within the χ² limit. Partial credit goes to a correct forward calculation matched to a framework, and to a fit on synthetic data that reports its uncertainty honestly.
