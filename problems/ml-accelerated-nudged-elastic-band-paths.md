---
id: ml-accelerated-nudged-elastic-band-paths
title: Learned surrogate for finding reaction paths with nudged elastic band
short: A learned model that makes the usual reaction path search run on cheap energies, with quantum checks only at the end.
field: chemistry
tags:
- nudged elastic band
- reaction paths
- machine learning
- surrogate model
- minimum energy path
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Minimum energy paths for reactions could be scanned across many variants in minutes, with quantum energies used only to confirm the final barrier.
target:
- metric: Mean absolute error in barrier heights from the surrogate-guided path versus the same path found with full quantum energies, held-out reactions
  goal: ≤ 1 kcal/mol
- metric: Number of quantum energy calls per reaction path, held-out reactions
  goal: ≤ 1/10 of a full nudged elastic band run
- metric: Wall time for one reaction path search of a 20-atom reaction, one 8-core CPU node, with the surrogate
  goal: ≤ 10 min
compute: A few CPU-weeks to generate training paths and fit the surrogate. Quantum energy calls for reference paths are the main cost.
starting_points:
- name: ASE
  url: https://gitlab.com/ase/ase
  note: Open Python library with a nudged elastic band implementation that can use any energy calculator.
- name: Sella
  url: https://github.com/zadorlab/sella
  note: Open code for saddle-point and transition-state search that can refine the surrogate path.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The nudged elastic band method finds the minimum energy path between a reactant and a product by moving a chain of images through the energy landscape. Each image needs an energy and forces from a quantum calculation, so a full path can take hundreds of calculations for a modest reaction.

The problem is to build a learned surrogate that predicts energies and forces along a path well enough to find the minimum energy path cheaply, and then to confirm the final barrier with quantum energies. The surrogate must generalize to reactions it was not trained on, and the final barrier must match the full quantum path within a small error.

If this works, a chemist could compare many variants of a reaction in the time it now takes to compute one path.

## Why it matters

Teams exploring how substituents change a reaction barrier need many paths. On day one, a group could scan a series of substituted reactants, rank them by barrier, and send only the most promising few to full quantum treatment.

## The benchmark

Status: **needed**.

Reference paths and barriers come from full nudged elastic band runs with quantum energies on a set of reactions, produced before the surrogate is frozen. A held-out set of reactions is chosen once by the benchmark keepers and not used in training. The harness compares surrogate-guided barriers with the full-quantum barriers, counts the quantum calls, and times a path search on one 8-core CPU node.

## What exists today

The nudged elastic band method is standard in many codes, and learned surrogates have been used to speed up path searches for small systems. The surrogate's error is usually tested on a few reactions, and its transfer to new chemistry is less well documented. Full quantum paths remain the reference.

## Where to start

Start with a small reaction set and run full quantum nudged elastic band paths to build training data. Fit a surrogate for energies and forces along the path, and use it to guide a path search. Compare the barrier from the surrogate path with the full quantum path, and refine the final path with a few quantum calls. Test on held-out reactions only after the training set is fixed.

## What counts

A submission meets the target if held-out barriers are within 1 kcal/mol of the full quantum values, using at most a tenth of the full nudged elastic band quantum calls, and a 20-atom path search finishes in 10 minutes on one 8-core node. Partial credit goes to a surrogate that works for one reaction class and to a validated barrier comparison on several reactions.
