---
id: gpu-lattice-monte-carlo-medium-nuclei
title: GPU lattice Monte Carlo for nuclei up to mass 40
short: A GPU code that puts nucleons on a grid in space and time and uses random sampling to compute the energies of nuclei up to mass 40.
field: nuclear
tags:
- lattice-effective-field-theory
- monte-carlo
- gpu
- nuclear-structure
- sign-problem
difficulty: 75
benchmark: needed
status: open
reviewed: false
unlocks: Lattice methods could give energies and clustering for medium nuclei with a clear link to the forces, and give other ab initio methods a shared check.
target:
- metric: Mean absolute error of ground-state energy vs. experiment, nuclei with A = 12 to 40, same interaction
  goal: ≤ 0.5 MeV per nucleon
- metric: Time to reach 0.2 MeV statistical error for an A = 40 system, one H100 GPU
  goal: ≤ 24 hours
- metric: Agreement with a cross-check code on a four-nucleon system with the same lattice settings
  goal: ≤ 0.1 MeV
compute: Many Monte Carlo samples on a GPU for each lattice setting. An open lattice code is a good start, and measured binding energies are needed for checks.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Lattice effective field theory puts nucleons on a grid in space and time, then uses Monte Carlo sampling to find the energies of the system. It has been used to study light nuclei and some heavier systems. It is one of the few ways to see clustering, such as alpha particles, directly from the forces. Its main obstacle is the sign problem. As the number of nucleons grows, positive and negative contributions cancel, and the statistical noise swamps the answer. Scaling to medium nuclei needs better sampling, better use of GPUs, and careful control of lattice artifacts. The problem asks for a GPU code that reaches nuclei up to mass 40 while keeping the statistical error below the target. Speed alone is not enough. The energies must also be right.

## Why it matters

Physicists who study clustering and the link between forces and structure would use it to predict observables that other methods do not reach. On day one, a user runs a set of lattice settings on an A = 40 system and compares the binding energies with a benchmark table.

## The benchmark

Status: **needed**.

Reference values are experimental binding energies for nuclei with mass numbers 12 to 40, and an established code's values for four-nucleon systems on the same lattice. The benchmark fixes a set of interactions and lattice settings before the freeze. A held-out set of nuclei, chosen by the benchmark keepers after the freeze, is used for the final score. The harness reruns each case on one H100 GPU, records the statistical error from the sampling, and compares the energies with the references.

## What exists today

Lattice effective field theory codes have given good results for light nuclei and some alpha-clustered states. Going heavier is hard. The sign problem makes the statistical error grow quickly with particle number, so the cost of reaching a given accuracy rises steeply. Improved sampling schemes help but do not remove the problem. Results for mid-mass nuclei are still limited to a few cases, and the lattice artifacts for each system need separate checks.

## Where to start

Start from an open lattice code for light nuclei, and reproduce a few known binding energies to confirm the setup. Profile the sampling step on a GPU, and move the costliest operations, such as the auxiliary-field updates, into batched GPU kernels. Study the sign problem on small systems first, and test one way to reduce it, such as a better choice of auxiliary field or an importance-sampling scheme. Scale to A = 12, then 24, then 40, checking each step against experiment and the cross-check code.

## What counts

The target is met when the mean error on the A = 12 to 40 set is within 0.5 MeV per nucleon, the A = 40 run reaches the statistical goal within a day on one H100, and the four-nucleon cross-check passes. Partial credit goes to a correct code for nuclei up to A = 12, or to a speed-up that meets the accuracy goal on a smaller set.
