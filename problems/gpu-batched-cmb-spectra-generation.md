---
id: gpu-batched-cmb-spectra-generation
title: Batched GPU generation of CMB power spectra
short: A solver that computes thousands of CMB spectra at once on a graphics card, to build training sets for fast emulators.
field: cosmology
tags:
- gpu
- cmb
- emulator
- boltzmann
- batching
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Emulators could be trained on far more models in days rather than months, which makes them more reliable across parameter space.
target:
- metric: Max relative difference in C_ℓ^TT and C_ℓ^EE for ℓ ≤ 2500 against CLASS at the same settings, over 1000 random ΛCDM models
  goal: ≤ 0.05%
- metric: 'Throughput: ΛCDM models per hour for C_ℓ^TT, C_ℓ^EE and C_ℓ^TE at ℓ ≤ 2500, one H100 GPU'
  goal: ≥ 100 000 models per hour
- metric: Fraction of 10⁶ random parameter draws for which the solver returns no result or a non-converged result, one H100 GPU
  goal: ≤ 0.01%
compute: One H100 GPU for production, plus a CPU reference code for checks. A few weeks to a few months for a strong engineer.
starting_points:
- name: CLASS
  url: https://github.com/lesgourg/class_public
  note: Reference solver whose outputs define the accuracy target.
- name: CAMB
  url: https://github.com/cmbant/CAMB
  note: A second reference solver, useful for cross-checking.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Emulators are fast stand-ins for a Boltzmann solver. They learn from a set of full runs and then return a spectrum almost instantly. Training a good emulator needs a large number of runs spread over the parameter space, and that is where most of the cost lies.

Standard solvers run one model at a time on a CPU. Launching many jobs on a cluster works, but each model is handled on its own core and the total cost is high. A graphics card could run many models together, but the mode equations are stiff at early times, and models with different parameters need different step sizes. Threads that run ahead or behind each other waste the hardware.

The problem asks for a batched solver that computes many CMB spectra at once, to the accuracy of a full CPU run, with very few failed models.

## Why it matters

Teams that build emulators for survey pipelines would use it on day one. Training a neural emulator for a new parameter set needs 10⁵ to 10⁶ spectra, and a batched solver turns months of cluster time into days.

## The benchmark

Status: **needed**.

Reference spectra come from CLASS run at fixed high-precision settings on random ΛCDM models drawn from the training prior before the code is frozen. A held-out set is drawn by the benchmark keepers after freezing, with parameter ranges wider than the training prior. The harness checks each spectrum against the reference and counts failed runs. Throughput is measured on one H100 GPU, and reference spectra are generated on one 64-core CPU node.

## What exists today

CLASS and CAMB run one model at a time on CPUs. Running many models is done by launching many jobs on a cluster, which is simple and reliable. GPU-native versions of Boltzmann solvers exist only in research form and are not in common use. Emulators trained on a modest number of runs are common, and they are accurate inside their training range but not reliably outside it.

## Where to start

Start with ΛCDM only and a fixed ℓ grid. Write the mode equations as a batched integrator where all models share one time grid, and handle the stiff early-time steps with an implicit scheme. Group models by how stiff they are to limit thread divergence. Check each batch against CLASS on a small sample before scaling up. Store only the final spectra, not the full mode history.

## What counts

Meets the target if all three lines pass. Partial credit for ΛCDM spectra that meet the accuracy line but run below the throughput line, or for throughput with accuracy shown only up to ℓ ≤ 1000.
