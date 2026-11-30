---
id: low-mode-deflated-disconnected-loops
title: Low-mode deflation for quark-disconnected correlators
short: A noise-reduction method for the quark-disconnected parts of lattice correlators, which are among the noisiest quantities in the field.
field: particle
tags:
- lattice-qcd
- stochastic-estimator
- deflation
- disconnected-diagrams
- variance-reduction
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Quantities that need disconnected loops, such as strange and charm contributions to nucleon properties, could be measured with errors that fit inside experimental uncertainties.
target:
- metric: Variance of the disconnected quark loop, relative to a point-source stochastic estimator at equal solver cost, one 8-GPU node
  goal: ≤ 0.2×
- metric: Bias of the estimator against an exact low-mode reference on a small lattice
  goal: ≤ 0.5σ
- metric: Time to produce all disconnected loops on one 64³ × 128 ensemble, one 8-GPU node
  goal: ≤ 12 h
compute: Requires the lowest eigenmodes of the Dirac operator on each ensemble, plus stochastic sources. Eigenvector computation is the main cost.
starting_points:
- name: QUDA
  url: https://github.com/lattice/quda
  note: GPU library with eigensolvers and solvers used in deflated measurements.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Some lattice quantities receive their contributions from quark loops that are not connected to the external source. Measuring these loops requires an estimate of the inverse Dirac operator's trace, which is usually done with random noise sources. The variance of this estimate is large, because the lowest eigenmodes of the operator carry much of the trace, and they fluctuate strongly from one configuration to the next.

Deflation removes the lowest eigenmodes exactly, and then the noise sources act on the rest of the spectrum. This cuts the variance, but it needs many eigenvectors on each ensemble, and the number that is enough depends on quark mass and volume. The eigenvector computation can cost more than the stochastic part.

The ask is a method that combines exact low modes with stochastic noise, with an error that is at most a fifth of a point-source estimator at equal cost, and with a bias test passed on a small exact reference.

## Why it matters

Strange and charm contributions to nucleon and meson observables, and some Higgs and dark matter inputs, depend on these loops. Lower noise makes these inputs precise enough to compare with experiment, which is the reason these calculations are run.

## The benchmark

Status: **needed**.

The reference is an exact low-mode calculation on a small public lattice, where all eigenmodes can be computed. The held-out part is a set of fine-lattice configurations generated after the method is frozen, with noise sources drawn from a seed set fixed in advance. The harness compares variance, bias and total cost against the point-source estimator. Reference hardware is one 8-GPU node.

## What exists today

Low-mode deflation with stochastic sources is used by several large collaborations, and it is a standard variance reduction for disconnected loops. Its gain depends on the number of eigenvectors and on the quark mass. Full public implementations are scarce, and the trade-off between eigenvector cost and noise reduction is set by hand for each study.

## Where to start

Compute the lowest eigenmodes of the Dirac operator on a small lattice, and check them against an exact reference. Add stochastic sources with deflation and measure the variance as the number of eigenvectors grows. Find the point where extra eigenvectors stop paying off, and fix that rule before the held-out test. Then move to a fine ensemble with light quarks.

## What counts

The method meets the target when its variance and bias meet the stated limits at equal cost on the held-out ensemble. Partial credit goes to a correct, unbiased estimator on the small lattice, and to a rule for the number of eigenvectors that works across two quark masses.
