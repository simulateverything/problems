---
id: gpu-drift-kinetic-neoclassical-solver
title: GPU solver for stellarator neoclassical transport
short: A GPU code that computes how fast particles and heat leak across magnetic surfaces in a stellarator, fast enough for design loops.
field: plasma
tags:
- neoclassical transport
- stellarator
- drift kinetics
- gpu
- fusion
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Stellarator designers could check transport for every candidate shape, not just a sample, and catch bad shapes before optimization.
target:
- metric: Monoenergetic transport coefficients vs a high-accuracy drift-kinetic reference, held-out configurations
  goal: Within 5%
- metric: Wall time per configuration, one H100 GPU
  goal: ≤ 1 s
- metric: Runs any stellarator boundary given in a standard file format, pass/fail on the benchmark suite
  goal: All suite cases run
compute: One configuration takes seconds on a GPU for a reduced solve. A full design loop needs thousands of solves per shape, so GPU access matters more than memory.
starting_points:
- name: JAX
  url: https://github.com/jax-ml/jax
  note: Array library with automatic differentiation and GPU support, a practical base for a new solver.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Inside a stellarator, particles drift across the magnetic field because the field is not uniform. Collisions then push them across surfaces, and that carries heat and particles out of the plasma. This is called neoclassical transport. Its size depends on the detailed shape of the field.

The standard approach solves a drift-kinetic equation for each surface. The equation is large and has many coupled parts, so each solve is costly. Designers need the answer for many shapes and many surfaces, which makes the cost add up.

This problem asks for a GPU solver for the drift-kinetic equation that returns the transport coefficients accurately, and that runs in about a second per configuration on a modern GPU. Speed alone is not enough: the coefficients must match a high-accuracy reference on configurations the solver has never seen.

## Why it matters

Stellarator design teams use transport coefficients to rank shapes and to set the target for turbulence studies. On day one, a team would run the solver on a few hundred candidate boundaries overnight and sort them by predicted loss.

## The benchmark

Status: **needed**.

Reference data are drift-kinetic coefficients computed with high-accuracy codes on a public set of stellarator configurations. A held-out set of configurations is generated with a fixed random seed after the solver is frozen, and each one is checked against the high-accuracy code. The test suite includes sharp-gradient cases where simple models usually fail.

The harness reports coefficient error and wall time on one H100 GPU.

## What exists today

Several open drift-kinetic codes compute neoclassical coefficients accurately, but most run on CPUs and take minutes to hours per configuration. A few are being ported to GPUs, and a fast reduced model can give answers in seconds with larger errors in some regimes. Honest status: accuracy is well established on CPUs, but a GPU code that is both fast and accurate across the full design range is not yet available.

## Where to start

Start with the reduced drift-kinetic equation for one surface and a small set of velocity grid points. Port the linear solve to the GPU with a preconditioned iterative method, and check each step against a CPU reference. Once single-surface results match, extend to full boundaries. Use automatic differentiation to produce shape sensitivities for free, which helps the design loop. Store the reference data with the code so the checks can be rerun.

## What counts

A solver that meets the accuracy target on held-out configurations, under one second per configuration on one H100 GPU, and passes the suite meets the goal. Partial credit goes to solvers that meet the accuracy target on the public set but run slower, or that run on a GPU with a looser accuracy.
