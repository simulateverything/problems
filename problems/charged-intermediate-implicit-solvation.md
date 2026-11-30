---
id: charged-intermediate-implicit-solvation
title: Solvation free energies of charged reaction intermediates
short: Predicts the solvation energy of charged, short-lived molecules in a reaction, a value that often decides which reaction path a chemist should trust.
field: chemistry
tags:
- charged-species
- implicit-solvent
- reaction-intermediates
- cavity
- quantum-chemistry
difficulty: 42
benchmark: needed
status: open
reviewed: false
unlocks: Mechanistic chemists could compare charged intermediates in several solvents on the same footing, instead of guessing which route is favoured in solution.
target:
- metric: Mean absolute error of solvation free energies of charged species vs measured or high-level reference values, held-out ions and intermediates
  goal: ≤ 2 kcal/mol
- metric: Wall time for one solvation free energy for a 40-atom charged species, one 16-core CPU node
  goal: ≤ 1 hour
- metric: 'Pass/fail: method gives a value for species with charge from +2 to -2 with a stated cavity model'
  goal: 'Yes'
compute: Uses a quantum calculation of the charged species in a continuum solvent for each state. Cost is that of a few geometry optimisations.
starting_points:
- name: xtb
  url: https://github.com/grimme-lab/xtb
  note: Open semi-empirical code with implicit solvation options, a sensible base for a fast check.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many reactions pass through charged intermediates that exist only briefly. Their solvation energy can change the reaction's preferred path by a large margin, so a wrong value can point a chemist to the wrong mechanism.

Continuum models handle neutral molecules reasonably well. For charged species, the result depends strongly on how the solvent cavity is defined around the charge, and standard choices can be off by several kcal/mol.

The task is to build a continuum treatment for charged species with a stated cavity model, and to show accurate solvation energies for held-out ions and intermediates.

## Why it matters

Organic and organometallic chemists would use it on day one to judge which of several charged routes is plausible in a given solvent, before running more costly calculations.

## The benchmark

Status: **needed**.

Reference data are measured solvation free energies of ions from published thermochemistry, and high-level reference solvation energies for charged intermediates from published studies. The benchmark keepers hold out species not used in tuning the cavity model. The harness reports errors on held-out species and run time on the stated CPU node.

## What exists today

Continuum models with charge-dependent cavities exist in standard quantum chemistry codes. Their errors for highly charged or small species are often several kcal/mol. Few tools provide a tested cavity model for a range of charges and solvents, and the best choices are still made by hand.

## Where to start

Start with monatomic ions and simple charged organic species, where measured solvation data exist. Compare several cavity definitions and pick one by fit on a subset. Then test on charged intermediates held out from the fit. Report the error by charge state. Use the same functional and basis for all species, so that cavity effects can be separated from other errors.

## What counts

Meets the target if the error, timing and charge-range lines hold on held-out species. Partial credit goes to a cavity model that meets the error line for singly charged species only, with that limit stated.
