---
id: machine-learned-xc-functional-coupled-cluster-data
title: Machine-learned exchange-correlation functional trained on coupled cluster data
short: A density functional whose form is learned from high-accuracy wavefunction data, aiming to reach coupled cluster quality at standard cost.
field: chemistry
tags:
- machine learning
- exchange-correlation
- density functional theory
- coupled cluster
- training data
difficulty: 82
benchmark: needed
status: open
reviewed: false
unlocks: A standard density functional code could give coupled cluster quality energies for many molecules, changing the default accuracy that chemists get for everyday work.
target:
- metric: Mean absolute error in atomization energies, reaction energies and barrier heights of held-out molecules versus CCSD(T) at the complete basis set limit
  goal: ≤ 1 kcal/mol
- metric: 'Transferability: error on a held-out set of molecules containing elements or bonding patterns absent from the training set, versus CCSD(T)'
  goal: ≤ 2 kcal/mol
- metric: Wall time for one 80-atom molecule single point with the learned functional, one 32-core CPU node
  goal: ≤ 2 h
compute: Several CPU-months to generate training data with coupled cluster and a further few weeks of GPU training. Reference generation is the main expense.
starting_points:
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open code that can generate coupled cluster reference data and run the learned functional in standard calculations.
- name: Libxc
  url: https://gitlab.com/libxc/libxc
  note: Library of functional forms that a learned model can be compared against.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Density functionals are fast but approximate. Coupled cluster is accurate but expensive. A machine-learned functional tries to bridge the two: it is trained on high-accuracy energies and densities for many molecules, and then used as a standard functional that costs about the same as today's codes.

The problem is to build such a functional so that it generalizes beyond its training molecules. The learned form must respect the basic physical constraints of exact functionals, such as the correct scaling with the density, and it must perform well on held-out molecules containing different elements and bonding patterns.

A functional that generalizes would give chemists coupled cluster quality in most routine calculations.

## Why it matters

Drug and materials chemists rely on density functional energies for many decisions each day. On day one, a team could rank candidate molecules with energies close to coupled cluster accuracy at the cost of a standard calculation.

## The benchmark

Status: **needed**.

Training data are coupled cluster energies and densities computed before the model is frozen, from a published set of molecules. A held-out set of molecules, including some with elements and bonding patterns absent from training, is chosen once by the benchmark keepers and kept out of all training and tuning. The harness reports errors on the held-out set and on the transfer set, and times one 80-atom single point on one 32-core CPU node.

## What exists today

Machine-learned density functionals have been trained on small sets of molecules and can reach good accuracy for those sets. Their transfer to new chemistry is often poor, and several have failed on conditions that were not in training. Hand-designed functionals remain the standard, with mean errors of a few kcal/mol for many energies.

## Where to start

Start with a small training set of molecules where coupled cluster densities and energies are available, and fit a simple learned correction to a standard functional. Enforce the exact constraints by design rather than by training. Add molecules in stages and test transfer at each stage on a held-out set. Keep the model's cost per grid point low enough to run in a standard code.

## What counts

A submission meets the target if held-out errors are at or below 1 kcal/mol for the main set and 2 kcal/mol on the transfer set, and an 80-atom single point runs within 2 hours on one 32-core node. Partial credit goes to a learned functional that meets the target on the main set and to a validated transfer test on one new element group.
