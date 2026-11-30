---
id: coupled-cluster-nuclei-beyond-mass-100
title: Coupled-cluster solver for nuclei heavier than mass 100
short: A method that brings ab initio energies to nuclei heavier than mass 100, which most current solvers cannot reach.
field: nuclear
tags:
- coupled-cluster
- heavy-nuclei
- basis-truncation
- ab-initio
- scaling
difficulty: 88
benchmark: needed
status: open
reviewed: false
unlocks: Heavy rare-earth and actinide nuclei could get energies from the forces, replacing phenomenological models in fission and decay studies.
target:
- metric: Ground-state energy vs. converged coupled-cluster reference, nuclei with A = 60 to 100, same interaction
  goal: ≤ 2 MeV mean absolute error
- metric: Wall time for an A = 120 calculation, one 64-core CPU node with one H100 GPU
  goal: ≤ 72 hours
- metric: Energy shift from basis truncation, compared with an untruncated run at A = 60
  goal: ≤ 0.5 MeV
compute: Large coupled-cluster calculations that need a GPU node and a lot of memory. A reference code and converged mid-mass results are needed for comparison.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Coupled-cluster theory is one of the few ab initio methods that reaches medium-mass nuclei with modest error. For heavier nuclei, the number of basis states and the cost of the equations grow so fast that calculations are often stopped early, or run in a truncated model space whose error is not well known. Reliable energies for nuclei beyond mass 100 would cover much of the rare-earth and actinide region. The problem asks for a method that cuts the cost for these nuclei without losing control of the error. It may use basis truncation, approximate triples, or better selection of important states. The error from each choice must be measured against converged results on lighter nuclei.

## Why it matters

Groups that study heavy nuclei for fission, decay, and reaction inputs would use these energies where no measurements exist. On day one, a user runs the method on a heavy nucleus of interest and compares its energy with the nearest measured neighbours.

## The benchmark

Status: **needed**.

Reference values come from converged coupled-cluster calculations for nuclei with mass numbers 60 to 100, using the same interaction. The benchmark fixes the nuclei and interaction files before the freeze. A held-out set of heavier nuclei is chosen after the freeze, with measured binding energies used as an extra check where available. The harness reports energy error against the references, the truncation shift at A = 60, and wall time on one 64-core CPU node with one H100 GPU.

## What exists today

Coupled-cluster calculations have been carried out for nuclei up to the mid-mass region with modern interactions, and for a few heavier cases with truncated model spaces. Their error bars are usually set by comparing several truncations. The cost rises steeply with basis size for heavier nuclei, and few open codes scale beyond mass 100. The honest state is that the heavy-nucleus region is still largely covered by phenomenological models.

## Where to start

Begin with a coupled-cluster code for mid-mass nuclei, and reproduce a converged energy for a nucleus near mass number 40. Measure how the energy changes when the model space is truncated, and find a truncation that keeps the shift small. Then test an approximate treatment of triples on the same cases. Move the largest contractions to the GPU, and check that the result is unchanged. Only then extend to nuclei near mass 60, and use the measured errors to set the target for heavier nuclei.

## What counts

The target is met when the heavy-nucleus errors are within 2 MeV on average, the mass-120 calculation fits the time limit, and the truncation shift is within 0.5 MeV at A = 60. Partial credit goes to a method that meets the accuracy goal up to mass 80, or to a truncation scheme whose error is measured correctly, even without a heavy result.
