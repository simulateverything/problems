---
id: held-out-generalising-docking-scoring-function
title: A docking score that ranks ligands by measured binding on new targets
short: A scoring function that estimates how tightly a docked ligand binds, and that keeps its ranking when tested on protein families it has never seen.
field: biology
tags:
- scoring function
- docking
- binding affinity
- generalisation
- machine learning
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: Docking results could be trusted to rank ligands for a new target, instead of working only on the families the scoring function was built on.
target:
- metric: Pearson correlation with measured binding affinities, held-out protein families with no close relatives in training (CASF-style split)
  goal: ≥ 0.6
- metric: 'Ranking within a single target: Spearman correlation, averaged over 20 held-out targets with at least 20 ligands each'
  goal: ≥ 0.5
- metric: Time to score 1,000 docked poses, one H100 GPU
  goal: ≤ 10 s
- metric: Licence
  goal: OSI-approved, weights and code public
compute: Training on public affinity and complex data needs a few hundred GPU-hours. Development across splits needs a few thousand.
starting_points:
- name: gnina
  url: https://github.com/gnina/gnina
  note: A docking and scoring tool with learned scoring functions that can be compared against.
- name: AutoDock-Vina
  url: https://github.com/ccsb-scripps/AutoDock-Vina
  note: A classic physics-inspired scoring function, a common baseline.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Docking programs produce many poses, and a scoring function must pick the best one and estimate how tightly the ligand binds. Classic scoring functions are fast but imprecise. Learned scoring functions have done better on familiar targets, but many of their gains disappear when the test proteins are unlike the training proteins.

The central difficulty is generalisation. A model can learn the families in its training set, and the benchmark can reward it for memorising near-copies. Honest tests must split the data by protein family and remove close relatives across the split.

The task is to build an open scoring function for docked poses that correlates with measured binding on held-out protein families, and that ranks ligands for a single target well enough to guide a choice.

## Why it matters

Drug discovery teams who use docking to pick compounds for a new target. They use it on day one to order the docked poses of a library and to choose which ligands to make, relying on the score's ranking.

## The benchmark

Status: **needed**.

Use a public affinity set of protein-ligand complexes, split by protein family so that the test families have no close relatives in training. Report correlation with measured affinities on the held-out families, and ranking within each target on the same split. Time the scoring of 1,000 poses on one H100, and report the median.

## What exists today

Classic and learned scoring functions are used in many docking pipelines. Their correlations with measured affinity are modest on new families, and their rankings within one target are often weaker still. Published scores on common benchmarks have been inflated by overlap between training and test sets, which makes honest comparison hard.

## Where to start

Build a family-level split of the affinity data and remove close relatives across it before training anything. Train a simple baseline on physics terms, then add learned terms and test each one on the held-out families. Report ranking within targets as well as overall correlation. Keep the test split sealed until the method is fixed.

## What counts

Meeting all targets earns full credit. Partial credit goes to a scoring function that meets the correlation target on held-out families, even if the within-target ranking target is missed.
