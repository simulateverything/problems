---
id: end-state-binding-energy-learned-correction
title: Learned correction that makes end-state binding energies rank ligands
short: A fast end-state method that estimates binding energy from two simulations, with a learned correction that makes its rankings closer to experiment.
field: biology
tags:
- end-state method
- mm-gbsa
- scoring
- machine learning
- binding affinity
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Teams could rank hundreds of ligands in a day, with a ranking that is more reliable than a plain end-state score.
target:
- metric: Spearman rank correlation vs experimental affinities, 20 held-out protein targets with at least 30 ligands each
  goal: ≥ 0.6 on average
- metric: Wall time per ligand, one H100 GPU, including the correction
  goal: ≤ 5 min
- metric: Error vs a relative free energy reference, same 20 targets, subset of 200 ligand pairs
  goal: RMSE ≤ 1.5 kcal/mol
compute: Training the correction on public affinity sets needs a few GPU-days. Scoring a library of ligands needs a few GPU-minutes per ligand.
starting_points:
- name: AmberTools
  url: https://ambermd.org
  note: Includes the end-state energy tools that a correction would sit on top of.
- name: gnina
  url: https://github.com/gnina/gnina
  note: A docking and scoring tool with learned scoring functions, useful for comparison.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

End-state methods estimate binding energy from simulations of the bound and unbound states, without changing the ligand step by step. They are much cheaper than alchemical free energy calculations, and they are often used to rank ligands. Their rankings are useful, but their absolute values are often off by several kcal/mol.

The hard part is the approximation. The method treats solvent and entropy in crude ways, and the error depends on the chemistry. A correction must help on new targets, not only on the ones used to fit it.

The task is to build an open end-state scorer with a learned correction, judged by how well it ranks ligands on held-out protein targets, with a cost that stays far below a relative free energy calculation.

## Why it matters

Medicinal chemists who screen a large set of ligands and need a ranking before they spend money on free energy runs. They use it on day one to order a list of analogues for synthesis or testing.

## The benchmark

Status: **needed**.

Use public binding affinity sets with experimental values, and hold out whole protein targets so that no target in the test set appears in training. Compare rankings with experimental values using rank correlation, and compare a subset of pairs with a relative free energy reference. Time the scoring of one ligand on one H100.

## What exists today

End-state methods are widely used in drug projects, and their rankings are better than random for many targets. Their absolute errors are large, and their correlations vary a lot from target to target. Learned scoring functions have improved some rankings, but their behaviour on new targets is a common weak point.

## Where to start

Start with a plain end-state score on a held-out set of targets, and measure its rank correlation per target. Fit a small correction on physics terms and ligand features, and test it on targets not used in fitting. Keep the correction simple and report which features it uses, so its failures can be understood. Add the relative free energy reference only on a subset, to keep the cost down.

## What counts

Meeting all targets earns full credit. Partial credit goes to a scorer that meets the rank correlation target on held-out targets, even if the error target is missed.
