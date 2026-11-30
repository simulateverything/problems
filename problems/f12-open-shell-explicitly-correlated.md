---
id: f12-open-shell-explicitly-correlated
title: Explicitly correlated methods for open-shell molecules
short: A way to make electron-pair calculations converge faster with basis size, extended to radicals and other open-shell molecules.
field: chemistry
tags:
- explicit correlation
- f12
- open shell
- basis set limit
- electron correlation
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Accurate energies for radicals and reactive intermediates could be reached with smaller basis sets, cutting the cost of studying reaction mechanisms with unpaired electrons.
target:
- metric: Mean absolute error in ionization energies and open-shell reaction energies versus CCSD(T) at the complete basis set limit, on held-out radical molecules of C, H, N, O, F
  goal: ≤ 0.5 kcal/mol
- metric: Basis set size needed to reach the target error, compared with standard CCSD(T) extrapolation
  goal: ≤ aug-cc-pVTZ-sized basis
- metric: Wall time for one 15-heavy-atom radical, one 32-core CPU node
  goal: ≤ 6 h
compute: Several CPU-days to implement and test each open-shell term and to generate reference data. Each test molecule takes hours on a multi-core node.
starting_points:
- name: Psi4
  url: https://github.com/psi4/psi4
  note: Open code with coupled cluster methods that a new explicitly correlated term can be added to.
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open Python code that makes it easy to test open-shell variants against reference numbers.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Standard methods for electron correlation describe the way electrons avoid each other by adding many basis functions. The energy then converges slowly as the basis set grows, so the answer is only accurate after a costly extrapolation. Explicitly correlated methods, usually called F12, add a term that depends directly on the distance between pairs of electrons, which speeds up convergence.

The problem is to extend these methods so that they are accurate for open-shell molecules with unpaired electrons, such as radicals. The new terms must remain stable when the spin is not zero, and they must work with standard density fitting so that the cost stays practical.

With such a method, a chemist could reach a given accuracy with a much smaller basis set, which matters most for radicals that are otherwise too expensive to study carefully.

## Why it matters

Physical organic chemists and combustion modellers need accurate energies for radicals to decide which reaction paths matter. On day one, a modeller could check an ionization energy or a radical reaction energy without running a very large basis set.

## The benchmark

Status: **needed**.

Reference energies come from published complete-basis-set CCSD(T) extrapolations for small radicals, generated before the new method is tested. A set of radical molecules is held out and chosen once by the benchmark keepers. The harness reports the mean error on that set and the basis size needed to hit the target error. Timings are measured on one 32-core CPU node.

## What exists today

Explicitly correlated methods are well developed for closed-shell molecules and give accurate results at moderate cost. Open-shell versions exist but are less common, and they are often slower or less stable for strongly spin-polarized systems. Standard extrapolated coupled cluster remains the reference, but it needs very large basis sets for radicals.

## Where to start

Begin by reproducing a closed-shell explicitly correlated energy in the chosen code. Add the open-shell reference determinant and test the spin-unrestricted version on small radicals such as the hydroxyl and methyl radicals. Compare against extrapolated reference values before extending to larger sets. Check stability for radicals with strong spin contamination.

## What counts

A submission meets the target if the held-out radical errors are at or below 0.5 kcal/mol with a basis no larger than aug-cc-pVTZ-sized and each run finishes within 6 hours. Partial credit goes to a working open-shell implementation on small radicals and to a validated test set with reference data.
