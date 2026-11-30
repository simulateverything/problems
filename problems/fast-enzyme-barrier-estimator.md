---
id: fast-enzyme-barrier-estimator
title: Quick enzyme barrier estimates that track full QM/MM
short: A method that estimates how high an enzyme reaction barrier is, using only a few hours of computing per enzyme.
field: biology
tags:
- reaction barriers
- qm/mm
- enzymes
- estimation
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Drug teams could rank many inhibitors or mutants by how well they slow an enzyme's chemistry, without a full mechanistic study for each one.
target:
- metric: Mean absolute error of barrier estimates against full QM/MM barriers, 100 held-out enzyme reactions
  goal: ≤ 2 kcal/mol
- metric: Rank correlation of estimated barriers across mutants of the same enzyme, against full QM/MM barriers
  goal: Spearman ρ ≥ 0.8
- metric: Wall time per enzyme with a 150-atom quantum region, one H100 GPU plus one 32-core CPU node
  goal: ≤ 4 h
compute: Generating the training set of full QM/MM barriers needs a few thousand GPU-hours. Each estimate then runs in hours.
starting_points:
- name: CP2K
  url: https://www.cp2k.org
  note: Open code for QM/MM calculations and reference barriers.
- name: xtb
  url: https://github.com/grimme-lab/xtb
  note: Fast semi-empirical quantum code, a candidate low-cost input for the estimator.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The height of a reaction barrier in an enzyme decides how fast the enzyme works, and a change in the barrier is the main way a drug or a mutation changes activity. Full QM/MM barriers are reliable, but they need a careful mechanistic study for each enzyme and each change, which makes screening impractical.

Simpler estimates exist. They use the reactant structure, a few geometric features, or a cheap quantum model, and they are useful for ranking. Their errors are large and vary across reaction types, and a ranking that looks good on one enzyme family can break on another. Estimating how confident the estimate is also matters, because a wrong barrier can look just as plausible as a right one.

The problem asks for a method that takes an enzyme and a reaction, and returns a barrier estimate with an error bar. The estimate should track full QM/MM barriers closely enough to rank the effects of mutations, and it should say when a case lies outside what it was trained on.

## Why it matters

Drug design groups use barrier estimates to rank inhibitors that act by blocking a chemical step, and enzyme engineers use them to rank mutants. On day one, a team would estimate barriers for a mutant library and pick the variants to study with full QM/MM.

## The benchmark

Status: **needed**.

Reference barriers come from full QM/MM calculations on enzyme reactions, generated with an open code such as CP2K or from published studies that report the same level of theory. Reactions are held out by enzyme family, and a blind set of reactions generated after the method is frozen gives the final score. The harness reports barrier error, rank correlation across mutants, and wall time on one H100 GPU and one 32-core CPU node.

## What exists today

Empirical and semi-empirical estimators are fast and can rank changes in a single enzyme family. Their errors are often several kcal/mol across families, and rank correlations drop when the mutations change the reaction mechanism. Full QM/MM remains the standard for trust, and open benchmark sets for enzyme barriers are small.

## Where to start

Generate full QM/MM barriers for a diverse set of enzyme reactions, then train a model that uses a cheap quantum descriptor of the reactant and a few geometric features. Include an uncertainty estimate from an ensemble. Hold out whole enzyme families during training. Test rankings across mutants of the same enzyme as the primary check, and report the cases where the estimate falls outside its training range.

## What counts

Full credit needs the barrier, rank and runtime targets on the blind set. Partial credit goes to an estimator that meets the rank target within one enzyme family and flags the cases it cannot rank reliably.
