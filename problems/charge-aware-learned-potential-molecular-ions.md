---
id: charge-aware-learned-potential-molecular-ions
title: Charge-aware learned potential for charged molecules
short: A learned model that handles charged molecules and long-range electrostatics, which simple models usually get wrong.
field: chemistry
tags:
- charged molecules
- electrostatics
- machine learning potential
- long range
- ions
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Charged drug molecules, ionic liquid components and protonated intermediates could be simulated with quantum-level electrostatics at a fraction of the cost.
target:
- metric: Mean absolute error in energies of held-out charged molecules versus CCSD(T) at the complete basis set limit, cations and anions with up to 40 atoms
  goal: ≤ 1.5 kcal/mol
- metric: Error in predicted dipole moments of held-out charged molecules versus CCSD(T)
  goal: ≤ 0.1 debye
- metric: Time for one energy and force evaluation of a 40-atom cation, one H100 GPU
  goal: ≤ 20 ms
compute: A few CPU-months to generate reference data for charged species and a few GPU-weeks to train. Reference calculations for ions are costly.
starting_points:
- name: MACE
  url: https://github.com/ACEsuit/mace
  note: Open learned potential framework that can be extended with charge inputs and long-range terms.
- name: TorchANI
  url: https://github.com/aiqm/torchani
  note: Open learned potential library for organic molecules that includes charged species, a useful baseline.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Charged molecules carry electrostatic interactions that reach far across the molecule. Most learned potentials cut off interactions at a short distance, and they learn the charge state poorly. As a result they give wrong energies and dipole moments for ions, and they can fail badly when a charged group moves.

The problem is to build a learned potential that takes the total charge as input, includes long-range electrostatics, and gives energies, forces and dipole moments close to coupled cluster on held-out charged molecules. The model must treat cations and anions alike, and must not be trained only on the neutral species that are easy to label.

Such a model would let chemists simulate charged intermediates and ionic species with reliable electrostatics.

## Why it matters

Electrochemists and protein chemists need to simulate charged groups and ions in their molecules. On day one, a team studying a protonated intermediate could run dynamics that keeps the charge in the right place and check the predicted dipole against their measurement.

## The benchmark

Status: **needed**.

Reference energies, forces and dipole moments come from coupled cluster calculations on charged molecules, generated before the model is frozen. A held-out set of cations and anions is chosen once by the benchmark keepers and kept out of training. The harness reports energy, dipole and force errors on that set, and times one evaluation of a 40-atom cation on one H100 GPU.

## What exists today

Learned potentials for ions and charged molecules exist, but many are trained on neutral species and extended by hand. Long-range electrostatics are often added through a separate term whose accuracy is not well checked. Coupled cluster references for charged species are costlier and less common than for neutral species.

## Where to start

Begin with small cations and anions and train a model that receives the charge as an input. Test the energies and dipoles against coupled cluster on held-out ions. Add a long-range electrostatic term and check whether it reduces the error for molecules with two charged groups. Extend the training set to larger ions and check the cost.

## What counts

A submission meets the target if held-out energies are at or below 1.5 kcal/mol, dipoles at or below 0.1 debye, and a 40-atom cation evaluation takes 20 ms or less on one H100. Partial credit goes to a model that handles cations well and to a validated electrostatic term on molecules with two charged groups.
