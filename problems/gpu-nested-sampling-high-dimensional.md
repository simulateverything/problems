---
id: gpu-nested-sampling-high-dimensional
title: GPU nested sampling for posteriors in dozens of parameters
short: Bayesian fits with dozens of parameters can take weeks of computer time, and this tool computes their posteriors and evidence on graphics chips in hours.
field: particle
tags:
- nested sampling
- bayesian
- gpu
- posterior
- evidence
difficulty: 80
benchmark: needed
status: open
reviewed: false
unlocks: Model comparison, which needs the evidence of each model, could be done for many models in a single study, instead of picking one or two.
target:
- metric: Log-evidence error against the reference value on analytic test likelihoods in 40 dimensions, with the reference computed to high precision
  goal: ≤ 0.1
- metric: Posterior mean error in units of the posterior width on a 40-dimensional Gaussian mixture, compared with the reference posterior
  goal: ≤ 0.05
- metric: Wall time for a 40-dimensional fit with an expensive likelihood of 10 ms per evaluation, one H100 GPU for batched evaluations
  goal: ≤ 2 h
compute: A GPU workstation or small cluster, and a likelihood that can be evaluated in batches. An attempt is a year or more of work by a team.
starting_points:
- name: dynesty
  url: https://github.com/joshspeagle/dynesty
  note: A nested sampling package for CPUs, which provides a reference for the sampling and evidence estimates.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Nested sampling is a method for Bayesian fits. It estimates the posterior distribution of the parameters and the evidence, which is the quantity used to compare models. It works by shrinking the region of parameter space that is still allowed, one step at a time, and it is reliable for many problems with a few parameters.

In dozens of dimensions, the allowed region becomes very thin and hard to find. Each step needs many likelihood evaluations, and the number of steps grows quickly with dimension. The likelihood of a global fit is often expensive, so a single run can take weeks. Batched GPU evaluation could help, but the sampler's steps depend on each other.

The task is to build a nested sampler that runs on GPUs, computes posteriors and evidence accurately in dozens of parameters, and finishes a realistic fit within hours.

## Why it matters

Model comparison and posterior estimation in phenomenology and cosmology need these fits. On day one, a team could run its high-dimensional fit on the sampler and compare the evidence with its current CPU run.

## The benchmark

Status: **needed**.

The reference values come from analytic test likelihoods, whose evidence and posterior are known to high precision, and from a long reference run of a standard CPU nested sampler. A fresh set of test likelihoods is generated after the sampler is frozen. The harness reports the log-evidence error and the posterior mean error on each test, and the time for the full fit on one NVIDIA H100 GPU.

## What exists today

Nested samplers on CPUs are accurate and widely used, and they are the standard for evidence computation in many fields. They are slow for expensive likelihoods in many dimensions. GPU implementations of nested sampling exist for simple likelihoods, but a general GPU sampler that is accurate on expensive, multi-modal problems in dozens of dimensions is not yet common.

## Where to start

Start with a CPU nested sampler on analytic test likelihoods in a few dimensions, and check the evidence against the known answer. Then increase the dimension, and find where the number of steps and the errors grow. Batch the likelihood evaluations on the GPU, and restructure the sampling steps so that many live points are updated together. Test on a set of likelihoods generated after the sampler is frozen.

## What counts

A solution meets the target if its evidence and posterior errors are within the stated limits on the test likelihoods, and its time meets the goal. Partial credit is given for a sampler that meets the accuracy goals in 20 dimensions, with the 40-dimensional results reported.
