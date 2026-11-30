---
id: density-corrected-dft-cheap-functional-error
title: Density-corrected DFT for cheaper accurate functionals
short: A shortcut that reduces the error of a density functional calculation by reusing a cheaper density, without changing the functional itself.
field: chemistry
tags:
- density functional theory
- functional error
- density-corrected
- benchmarking
- reaction energies
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Chemists could get more accurate density functional energies for many reactions at almost no extra cost, using a simple correction step.
target:
- metric: Mean absolute error in reaction energies versus CCSD(T) at the complete basis set limit, on held-out reactions of C, H, N, O molecules
  goal: ≤ 1.5 kcal/mol for the corrected protocol
- metric: Improvement over the same functional without correction, averaged over the held-out reactions
  goal: ≥ 30% lower mean error
- metric: Extra cost of the correction relative to one standard DFT single point, one 16-core CPU node
  goal: ≤ 1.5 times the cost
compute: A few CPU-days to generate reference data and run the test set. The correction itself adds little cost to each calculation.
starting_points:
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open code with density functional and Hartree-Fock routines to test the correction on.
- name: Libxc
  url: https://gitlab.com/libxc/libxc
  note: Library of exchange and correlation functionals that makes it easy to swap functionals.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A density functional calculation has two sources of error. One is the functional, the recipe that turns the electron density into an energy. The other is the density itself, which the functional may get slightly wrong. For many reactions the error from the density can be much smaller than the error from the functional, so using a better density can improve the answer.

The problem is to find a simple, general rule for choosing a better density, such as one from a cheaper or different calculation, and to use it in a single correction step on top of a standard functional. The rule must work across the chemistry of main-group molecules and should not need tuning for each reaction class.

If such a rule works well, the most common calculations in chemistry would become more accurate without a change in the code that most people already run.

## Why it matters

Medicinal and process chemists run thousands of density functional calculations to rank reactions and conformers. On day one, a team screening candidate reactions could apply the correction to their existing workflow and get a more reliable ranking.

## The benchmark

Status: **needed**.

Reference energies come from coupled cluster calculations extrapolated to the complete basis set limit, published before the correction is frozen. A held-out set of reactions is chosen once by the benchmark keepers and never used in the design of the rule. The harness reports the mean error of the corrected and uncorrected functional on that set, and times one correction step on one 16-core CPU node.

## What exists today

Density-corrected approaches have been shown to reduce functional errors for some reaction types, but their benefit is uneven. They can fail when the density is far from the ground-state form, for example in stretched bonds or anions. Standard functionals remain the default, and their typical errors for reaction energies are a few kcal/mol.

## Where to start

Start with a small reaction set where the uncorrected error is already known. Replace the density with one from a different functional or from Hartree-Fock, and measure how much the energy changes. Look for a simple rule that predicts when the change helps. Test the rule on a set of reactions not used to choose it, and report the cases where it hurts.

## What counts

A submission meets the target if the held-out mean error is at or below 1.5 kcal/mol and at least 30% lower than the uncorrected functional, at no more than 1.5 times the cost. Partial credit goes to a correction that helps on one reaction class and to a clear list of where it fails.
