---
id: gpu-continuum-discretized-breakup-solver
title: GPU continuum-discretized coupled-channels solver for breakup
short: A GPU code for reactions in which a loosely bound projectile, such as a deuteron, breaks apart on a target.
field: nuclear
tags:
- cdcc
- breakup
- gpu
- coupled-channels
- reaction-theory
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Breakup reactions of loosely bound nuclei could be modelled quickly for many targets and energies, which makes fits and predictions practical.
target:
- metric: Elastic breakup and elastic cross sections for deuteron scattering vs. a converged reference calculation, same potentials
  goal: ≤ 2% relative
- metric: Wall time for one deuteron-nucleus calculation at a fixed energy with a full continuum basis, one H100 GPU
  goal: ≤ 2 hours
- metric: 'Test: the continuum discretization converges, with the change in cross sections reported at each step'
  goal: Pass
compute: Large sets of coupled equations for the continuum states of the projectile, on one GPU. Needs a reference calculation and potentials for the three-body system.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Some projectiles, such as the deuteron, break apart easily when they hit a target. This breakup removes flux from the elastic channel and changes the angular distributions, and it must be included to describe the data. The continuum-discretized coupled-channels method replaces the continuum by a finite set of states and solves coupled equations for them. The number of states and the number of partial waves set the cost, which is large for heavier targets and higher energies. The problem asks for a GPU solver that reaches the same answers as converged calculations, with a convergence report and a clear speed gain.

## Why it matters

Reaction theorists and experimental groups using light loosely bound beams would use the solver to interpret elastic and breakup measurements. On day one, a user computes the deuteron elastic cross section at one energy and compares it with a measured data set.

## The benchmark

Status: **needed**.

Reference values are converged continuum-discretized calculations for deuteron scattering on a few targets at fixed energies, from an established code. The benchmark fixes the targets and energies before the freeze. A held-out set of targets and energies, chosen by the benchmark keepers after the freeze, is used for the final score. The harness reports the cross-section differences, the convergence in the continuum basis, and the GPU run time on one H100.

## What exists today

Continuum-discretized coupled-channels codes are established for deuteron breakup, and they have been used to analyse many reactions. Their cost grows with the number of continuum bins and partial waves, and they run mostly on CPUs. Some GPU work exists, but a general, tested GPU solver with convergence reporting is not standard. Results for heavier targets are less often reported.

## Where to start

Reproduce one published deuteron elastic cross section on a light target with a standard continuum-discretized code. Map the time spent in each part of the calculation, and port the largest matrix operations to the GPU. Check the results against the CPU version bin by bin. Then increase the continuum basis and the partial waves, checking convergence at each step. Extend to a heavier target and a higher energy.

## What counts

The target is met when the cross sections agree within 2% of the reference on the held-out cases, the GPU run fits the time limit, and the convergence report is complete. Partial credit goes to a correct solver for light targets, with the speed-up over the CPU version reported.
