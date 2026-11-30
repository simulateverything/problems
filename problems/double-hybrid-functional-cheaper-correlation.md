---
id: double-hybrid-functional-cheaper-correlation
title: Double-hybrid functionals with a cheaper correlation step
short: A class of density functionals that adds a wavefunction-style correlation step, made cheap enough for everyday molecules.
field: chemistry
tags:
- double hybrid
- density functional theory
- mp2
- correlation
- thermochemistry
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Routine calculations on medium molecules could reach double-hybrid accuracy, which is markedly better than standard hybrids for many energies.
target:
- metric: Mean absolute error in atomization energies and reaction energies of held-out main-group molecules versus CCSD(T) at the complete basis set limit
  goal: ≤ 1.5 kcal/mol
- metric: Wall time for one 100-atom molecule single point, one 32-core CPU node
  goal: ≤ 4 h
- metric: Cost relative to a standard hybrid functional on the same molecule and node
  goal: ≤ 3 times the cost
compute: A few CPU-months to build and test the method. Each reference molecule needs a coupled cluster run, which dominates the cost.
starting_points:
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open code with density fitting and MP2 routines that a double-hybrid correlation step can build on.
- name: Psi4
  url: https://github.com/psi4/psi4
  note: Open code with double-hybrid functionals and reference wavefunction methods for comparison.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Double-hybrid functionals mix a fraction of exact exchange with a second-order correlation term borrowed from wavefunction theory. They are among the most accurate density functionals for energies, but their second-order step scales steeply with molecule size, which limits them to small systems in practice.

The problem is to make the correlation step cheap enough for molecules of around 100 atoms, using density fitting and other standard speedups, while keeping the energies close to the full calculation. The method must be tested on held-out molecules and must not depend on the particular molecules used for its development.

A cheap double hybrid would bring a noticeably more accurate energy into the routine calculations that most chemists run.

## Why it matters

Organic and medicinal chemists choosing between mechanistic routes or conformers rely on accurate relative energies. On day one, a group could rank conformers of a 100-atom drug candidate with an energy that is closer to coupled cluster than a standard hybrid gives.

## The benchmark

Status: **needed**.

Reference atomization and reaction energies come from complete basis set coupled cluster calculations for small and medium molecules, collected before the method is frozen. A held-out set of molecules is chosen once by the benchmark keepers. The harness reports the mean energy error on that set and times one 100-atom single point on one 32-core CPU node, along with the ratio to a standard hybrid.

## What exists today

Double-hybrid functionals are available in several codes and reach mean errors below 2 kcal/mol for main-group energies. Their correlation step scales steeply with size, and most published uses are on small molecules. Reduced-cost variants exist but usually lose some accuracy.

## Where to start

Begin with a published double-hybrid functional and time its correlation step on molecules of increasing size. Add density fitting and a frozen core if the error stays small, and test each change on a small reference set. Check how the error changes for reaction energies as well as atomization energies. Freeze the method before the held-out test.

## What counts

A submission meets the target if held-out energy errors are at or below 1.5 kcal/mol, a 100-atom molecule runs within 4 hours on one 32-core node, and the cost stays within three times a standard hybrid. Partial credit goes to a faster correlation step that keeps the error on the small reference set and to a timing study that shows where the cost goes.
