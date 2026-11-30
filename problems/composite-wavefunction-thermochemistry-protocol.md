---
id: composite-wavefunction-thermochemistry-protocol
title: A cheap composite protocol for accurate reaction energies
short: A fixed recipe that combines several cheap calculations to predict reaction energies close to the expensive gold standard.
field: chemistry
tags:
- thermochemistry
- coupled cluster
- composite methods
- reaction energies
- basis sets
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Reaction energies for medium organic molecules could be predicted at near gold-standard accuracy on a workstation, instead of only for small test molecules.
target:
- metric: Mean absolute error in reaction energies versus CCSD(T) at the complete basis set limit, on held-out reactions of C, H, N, O molecules with 10 to 20 heavy atoms
  goal: ≤ 1 kcal/mol
- metric: Wall time for one 20-heavy-atom molecule, one 32-core CPU node
  goal: ≤ 12 h
- metric: Cost reduction versus the reference CCSD(T) protocol on the same molecule, same node
  goal: ≥ 5 times cheaper
compute: A workstation or small cluster node per molecule for a few hours to a day. The recipe itself is fixed, so the main cost is testing it.
starting_points:
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Python code that runs the coupled cluster and basis set steps needed to assemble such a recipe.
- name: Psi4
  url: https://github.com/psi4/psi4
  note: Open code with a long record of composite thermochemistry scripts to compare against.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Coupled cluster with single, double and perturbative triple excitations, written CCSD(T), is the standard that chemists trust for molecular energies. Running it with a large basis set is costly, so chemists often combine several smaller calculations into a composite recipe that estimates the large-basis answer.

The problem is to design a single fixed recipe, with the same steps and the same extrapolation rules for every molecule, that predicts reaction energies within about 1 kcal/mol of the best reference values. The recipe must be cheap enough for medium-sized molecules and must not need a tuning step for each new reaction.

A good recipe would let a researcher screen many candidate reactions with a trusted error estimate, which is currently only practical for the smallest molecules.

## Why it matters

Process chemists and reaction-mechanism researchers use reaction energies to decide which route to try in the lab. On day one, a researcher could rank five candidate syntheses by predicted energy and send only the best one to the bench.

## The benchmark

Status: **needed**.

Reference energies come from published CCSD(T) calculations at the complete basis set limit for the same small molecules, plus a set of reactions whose molecules are held out and chosen once by the benchmark keepers. The harness reports the mean absolute error on that held-out set, and it times each run on one 32-core CPU node. The recipe is frozen before the held-out molecules are generated.

## What exists today

Several established composite recipes exist and give good accuracy for small molecules, with errors near 1 kcal/mol. Their cost rises steeply with molecule size, and they usually include steps that were fitted to a particular test set. Their accuracy for larger, more flexible molecules is less well known.

## Where to start

Start from a published composite recipe and measure which of its steps contribute most of the cost and which contribute most of the error. Replace expensive steps with local or density-fitted versions, and check the change on the reference reactions. Freeze the recipe before testing on the held-out molecules. Keep every extrapolation rule fixed across molecules so the protocol stays a protocol.

## What counts

A submission meets the target if it reaches 1 kcal/mol mean error on the held-out reactions within 12 hours per molecule on one 32-core node. Partial credit goes to a recipe that is accurate on the small reference set and to one that reduces cost by a factor of five at the same error.
