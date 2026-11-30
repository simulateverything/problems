---
id: hubbard-cluster-spectrum-surrogate
title: A surrogate for exact spectra of small Hubbard clusters
short: A fast model that predicts the energy spectrum of small clusters of interacting electrons, matched to exact diagonalization.
field: quantum-matter
tags:
- exact diagonalization
- surrogate
- hubbard cluster
- spectrum
- emulator
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: Cluster-based methods, which need many spectra, could skip repeated exact solves for each parameter set.
target:
- metric: Lowest 10 eigenvalues vs exact diagonalization on held-out parameters, 8-site Hubbard cluster, max error
  goal: ≤ 10⁻³ t
- metric: Spectral weight at the lowest excitations vs exact, held-out parameters, relative error
  goal: ≤ 2 %
- metric: Time to evaluate 100,000 parameter points, one H100 GPU
  goal: ≤ 10 min
compute: Exact diagonalization of small clusters to build the training set, then fast evaluation of the surrogate. A workstation is enough for the training data.
starting_points:
- name: QuTiP
  url: https://qutip.org
  note: Python tools for exact diagonalization of small quantum systems, useful for the reference data.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Exact diagonalization of a small cluster of interacting electrons gives the full energy spectrum, which is used in many methods. Each parameter set needs a new diagonalization, and methods that scan many parameters repeat it many times. Most of that work is redundant, because the spectrum changes smoothly with the parameters.

A surrogate model can learn that smooth dependence and give the spectrum for a new parameter set in a fraction of the time. Its value depends on accuracy at the held-out points, and on how many levels it can reproduce, since crossings between levels are hard to learn.

The task is a surrogate for the low-lying spectrum of an eight-site Hubbard cluster across hopping, interaction and filling. It must match exact diagonalization on held-out parameters and must reproduce level crossings.

## Why it matters

Methods that use cluster spectra, such as cluster perturbation schemes and some embedding methods, would run faster with a reliable surrogate. Students could also use it to explore cluster physics.

## The benchmark

Status: **needed**.

Reference data come from exact diagonalization of an eight-site Hubbard cluster at the parameter values used. The benchmark uses 1,000 held-out parameter sets, chosen after the surrogate is frozen, including points near level crossings. The harness reports the eigenvalue error, the spectral weight error, and the evaluation time on one reference GPU.

## What exists today

Exact diagonalization is standard and fast for eight-site clusters. Surrogate models for spectra have been tried on small systems, and they reproduce smooth parts well. Crossings and near-degeneracies are harder, and a benchmarked surrogate for this task is not common.

## Where to start

- Diagonalise a four-site cluster over a grid of parameters, and train a simple regression on the lowest levels.
- Test on held-out parameters, and track the error near level crossings.
- Extend to eight sites, and add the spectral weights.
- Run the final held-out check on the frozen model.

## What counts

Meeting the eigenvalue and weight targets on the held-out parameters earns full credit. A surrogate that matches the lowest levels away from crossings earns partial credit.
