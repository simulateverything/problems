---
id: reaction-barrier-functional-within-one-kcal
title: Density functional for reaction barriers within 1 kcal/mol
short: A density functional fitted and tested so that the height of reaction barriers is predicted to within about one kilocalorie per mole.
field: chemistry
tags:
- density functional theory
- reaction barriers
- exchange correlation
- kinetics
- functional design
difficulty: 42
benchmark: needed
status: open
reviewed: false
unlocks: Reaction rates could be estimated with a standard density functional code at a level of accuracy that is currently only reached by expensive methods.
target:
- metric: Mean absolute error in reaction barrier heights of held-out reactions versus CCSD(T) at the complete basis set limit, for C, H, N, O organic reactions
  goal: ≤ 1 kcal/mol
- metric: Mean absolute error in reaction energies of the same held-out reactions versus the same reference
  goal: ≤ 1.5 kcal/mol
- metric: Wall time for one 30-heavy-atom transition state search single point, one 32-core CPU node
  goal: ≤ 6 h
compute: A few CPU-months to design, fit and test the functional. The reference barrier set is the largest cost, and each reference point needs coupled cluster time.
starting_points:
- name: Libxc
  url: https://gitlab.com/libxc/libxc
  note: Library of exchange and correlation forms to build a new functional from.
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open code with density functional routines to fit and test the new functional.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A reaction barrier is the energy hump a molecule must climb to react. Its height sets how fast the reaction runs, so chemists need it accurate to a kilocalorie per mole or better. Most density functionals are off by several kcal/mol for barriers, and the errors depend strongly on the type of reaction.

The problem is to design a density functional whose errors on barrier heights stay near 1 kcal/mol across a broad set of organic reactions, while keeping the reaction energies accurate too. The functional must be fitted on one set of reactions and tested on a held-out set that was not used in the fit.

A functional with this accuracy would let mechanism studies run on standard codes with rates that are close to the best calculations.

## Why it matters

Physical organic chemists and process developers use barrier heights to predict which pathway a reaction takes and how fast it goes. On day one, a team could check two competing mechanisms for a synthetic step and see which barrier is lower with an error they can trust.

## The benchmark

Status: **needed**.

Reference barriers and reaction energies come from published coupled cluster calculations extrapolated to the complete basis set, collected before the functional is frozen. A held-out set of reactions is chosen once by the benchmark keepers and never used in the fit. The harness reports the barrier and reaction energy errors on that set and times one transition state single point on one 32-core CPU node.

## What exists today

Several functionals have been designed for barrier heights, and some reach mean errors near 1.5 kcal/mol on common benchmark sets. Their errors grow for larger molecules and for reactions outside the fitting set. Coupled cluster is accurate but costs far more per structure.

## Where to start

Start with an established barrier benchmark and check which existing functionals have the smallest errors. Build a new functional by adding a few parameters to a known form and fit them by least squares to a training split. Test on a separate split and on any held-out reactions, and keep the number of parameters small to avoid overfitting. Compare the resulting energies with the reference after each change.

## What counts

A submission meets the target if the held-out barrier error is at or below 1 kcal/mol and reaction energy error at or below 1.5 kcal/mol, with a 30-heavy-atom single point under 6 hours on one 32-core node. Partial credit goes to a functional that meets the barrier target on a single reaction class and to a clean held-out test on the full set.
