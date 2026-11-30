---
id: solution-redox-potentials-organic
title: Reduction potentials of organic molecules in solution
short: Predicts the voltage at which an organic molecule takes up or gives up an electron in a solvent, which decides whether it works in batteries and redox reactions.
field: chemistry
tags:
- redox-potential
- electrochemistry
- solvation
- organic-molecules
- batteries
difficulty: 48
benchmark: needed
status: open
reviewed: false
unlocks: Battery and electrochemistry teams could screen organic redox molecules for a target voltage before synthesising them.
target:
- metric: Mean absolute error of reduction potentials vs measured electrochemical values in the same solvent, held-out organic molecules
  goal: ≤ 0.1 V
- metric: Wall time for one potential prediction for a 40-atom molecule, one 32-core CPU node
  goal: ≤ 1 day
- metric: 'Pass/fail: method reproduces the measured ranking of at least ten held-out molecules in one solvent'
  goal: 'Yes'
compute: Each prediction needs geometry optimisations and free energies for the neutral, reduced and oxidised forms, with a continuum or explicit solvent. Cost is set by the solvent model.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A redox-active molecule takes up or gives up electrons at a voltage set by its structure and its solvent. That voltage decides whether a molecule can store charge in a battery, or drive a reaction in an electrochemical cell. Designers need the value before they make the compound.

Predicting the voltage requires the free energies of the molecule in two charge states, and both depend strongly on how the solvent surrounds the charge. Continuum solvent models often miss this, and the error can reach several tenths of a volt.

The task is to build a method that predicts reduction potentials of organic molecules in a stated solvent, with error stated on molecules held out from tuning.

## Why it matters

Battery and flow-cell developers would use it on day one to shortlist organic redox materials for a target voltage. Electrosynthesis chemists would use it to choose the right reagent for a reduction.

## The benchmark

Status: **needed**.

Reference data are measured reduction potentials of organic molecules in the same solvent, from the published electrochemistry literature. The benchmark keepers hold out a set of molecules not used in tuning, including one solvent not used in training. The harness reports potential errors and ranking on the stated CPU node.

## What exists today

Quantum calculations of reduction potentials with continuum solvent models are standard and fast. Their errors are often several tenths of a volt, and they depend on the solvent model and on how the reference electrode is treated. Explicit-solvent methods are more accurate but costly, and few open tools provide a tested workflow.

## Where to start

Start with a small quinone family, where measured potentials in one solvent are widely reported. Compute the free energies of the neutral and reduced forms with a continuum model, and check the raw error. Add a correction for the reference electrode and for the solvent. Then test on molecules and a second solvent held out from the first fit. Keep the reference electrode convention written down and fixed.

## What counts

Meets the target if the error and ranking lines both hold on held-out molecules in a stated solvent. Partial credit goes to a method that gets the ranking right for one class of molecules, with the class named.
