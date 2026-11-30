---
id: adaptive-selected-ci-with-error-bars
title: Selected configuration interaction with reliable error bars
short: A method that picks the most important electron arrangements and reports how far its energy could still be from the exact answer.
field: chemistry
tags:
- configuration interaction
- selected ci
- error estimate
- electron correlation
- strong correlation
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could run near-exact calculations on strongly correlated molecules and know the size of the remaining error, instead of guessing from a convergence trend.
target:
- metric: Error in total energy versus full configuration interaction on held-out small molecules, using the method's own error estimate as the bound
  goal: ≤ 1 mhartree, with error estimate covering the true error
- metric: Active electrons and orbitals handled for a test molecule, one 64-core CPU node, wall time
  goal: ≥ 40 correlated electrons, ≤ 24 h
- metric: 'Reliability: fraction of held-out cases where the reported error bar contains the true error'
  goal: ≥ 95% of cases
compute: A few CPU-months to build and test the selection and the error estimator. Full runs for the hardest test molecules take a day on a 64-core node.
starting_points:
- name: Quantum Package
  url: https://github.com/QuantumPackage/qp2
  note: Open code with selected configuration interaction methods that the error estimator can be built into.
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open code with full configuration interaction on small systems for exact references.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Full configuration interaction is the exact answer for a given set of orbitals, but the number of electron arrangements grows far too fast for molecules with more than a few electrons. Selected configuration interaction chooses the arrangements that matter most, and it gives an energy that improves as more are added.

The problem is to make this selection come with an honest error bar. The method must estimate how far its energy is from the exact value, and the estimate must hold on molecules where the important arrangements are hard to predict, such as bonds that are breaking or metal centres.

With a trustworthy error bar, a chemist can stop when the answer is good enough and know it, rather than running until the energy stops moving.

## Why it matters

Theoretical chemists use selected methods as reference values to test cheaper approximations. On day one, a group developing a new density functional could use the method to produce an exact-quality energy for a stretched molecule and check their functional against it.

## The benchmark

Status: **needed**.

Reference values come from full configuration interaction on small molecules, run before the method is frozen. A held-out set of larger molecules with strong correlation is chosen once by the benchmark keepers, and their reference energies come from converged extrapolation published before the test. The harness records the energy error, whether each error bar covers the true error, and the wall time on one 64-core CPU node.

## What exists today

Selected configuration interaction codes can reach near-exact energies for molecules with tens of correlated electrons, given enough compute. Their error is usually judged by convergence with the number of selected arrangements, which can be misleading when the selection misses important ones. Extrapolation schemes help but are not guaranteed.

## Where to start

Start with a small molecule where full configuration interaction gives the exact answer and measure how the selected energy converges. Build a simple error estimator from the size of the discarded arrangements, then check it against the exact result. Test on stretched bonds, where the selection is hardest. Scale to larger active spaces only after the estimator is calibrated on the small set.

## What counts

A submission meets the target if at least 95% of held-out error bars cover the true error and the energy error stays below 1 mhartree on molecules with at least 40 correlated electrons in 24 hours or less on one 64-core node. Partial credit goes to a calibrated estimator on small molecules and to a converged energy on a strongly correlated test case.
