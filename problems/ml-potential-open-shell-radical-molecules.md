---
id: ml-potential-open-shell-radical-molecules
title: Learned potential for radicals and open-shell molecules
short: A learned model that handles molecules with unpaired electrons, which most learned potentials are not built for.
field: chemistry
tags:
- radicals
- open shell
- machine learning potential
- spin
- reactive intermediates
difficulty: 62
benchmark: needed
status: open
reviewed: false
unlocks: Dynamics of radical intermediates in combustion and organic synthesis could be followed at quantum-level energies, without a separate quantum calculation for each step.
target:
- metric: Mean absolute error in energies of held-out radicals versus CCSD(T) reference energies, for molecules of C, H, N, O with up to 20 heavy atoms
  goal: ≤ 1 kcal/mol
- metric: Mean absolute error in forces versus the same reference, on held-out radical geometries, including stretched bonds
  goal: ≤ 1.5 kcal/mol/Å
- metric: Time for one energy and force evaluation of a 30-atom radical, one 32-core CPU node
  goal: ≤ 20 ms
compute: A few CPU-months to generate open-shell coupled cluster references and a few GPU-weeks to train. Inference is cheap enough for CPU use.
starting_points:
- name: MACE
  url: https://github.com/ACEsuit/mace
  note: Open learned potential framework that can be trained on open-shell reference data.
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open code with unrestricted coupled cluster to produce the reference energies.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most learned potentials are trained on closed-shell molecules, where all electrons are paired. Radicals have an unpaired electron, and their energy surfaces can change sharply with spin and with bond stretching. A model trained only on closed-shell data tends to fail for radicals and for the reactions that make them.

The problem is to train a learned potential that gives energies and forces for radicals with errors close to coupled cluster on held-out geometries. The model must include the spin state in its input, or handle it in another clear way, and must be stable along stretched bonds where spin contamination in the reference is a risk.

A radical-aware model would let combustion and synthesis groups follow radical intermediates without a quantum calculation at every step.

## Why it matters

Combustion and polymerization chemists need to follow radical intermediates over time. On day one, a group could run dynamics of a suspected radical intermediate and see whether it fragments in the way their mechanism predicts.

## The benchmark

Status: **needed**.

Reference energies and forces come from unrestricted coupled cluster calculations on radical geometries, with spin contamination checked before the model is frozen. A held-out set of radicals is chosen once by the benchmark keepers and kept out of training. The harness reports energy and force errors on that set, including stretched geometries, and times one evaluation of a 30-atom radical on one 32-core CPU node.

## What exists today

Learned potentials for radicals are rare, and most are trained on a few small species. Their accuracy for stretched bonds and for radicals outside the training set is often unknown or poor. Quantum calculations remain the reliable choice but are too costly for long trajectories.

## Where to start

Start with a set of small radicals with reliable coupled cluster energies and fit a model that takes the spin as an input. Check the spin contamination of each reference. Add stretched geometries to the training set and test the forces on them. Extend to larger radicals only after the small set passes the held-out test.

## What counts

A submission meets the target if held-out radical energies are at or below 1 kcal/mol, forces are at or below 1.5 kcal/mol/Å, and a 30-atom evaluation takes 20 ms or less on one 32-core node. Partial credit goes to a model that handles small radicals well and to a validated test on stretched bonds.
