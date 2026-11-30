---
id: spin-clean-open-shell-coupled-cluster
title: Spin-clean coupled cluster for radicals and excited doublets
short: A coupled cluster method for open-shell molecules that does not mix in the wrong spin state, giving reliable energies for radicals.
field: chemistry
tags:
- coupled cluster
- open shell
- spin contamination
- radicals
- electron correlation
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Chemists studying radicals and reaction intermediates could trust coupled cluster energies without checking for spin errors by hand.
target:
- metric: Spin contamination, measured as deviation of the expectation value of S-squared from the exact value, on held-out radicals with strong spin polarization
  goal: ≤ 0.01 on the S-squared scale
- metric: Mean absolute error in reaction energies of radicals versus high-level reference data, on held-out reactions of C, H, N, O
  goal: ≤ 1 kcal/mol
- metric: Wall time for one 20-heavy-atom radical single point, one 32-core CPU node
  goal: ≤ 12 h
compute: A few CPU-weeks to implement, debug and test the method on radical sets. Reference calculations for each radical are the main cost.
starting_points:
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open code with unrestricted and restricted coupled cluster methods to build on.
- name: Psi4
  url: https://github.com/psi4/psi4
  note: Open code with a long record of open-shell coupled cluster, useful for cross-checking.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Coupled cluster is the most reliable routine method for molecular energies when the molecule has all electrons paired. Radicals have an unpaired electron, and the standard open-shell versions can mix in states with the wrong total spin. This spin contamination shifts energies, sometimes by several kcal/mol, and it often goes unnoticed.

The problem is to build an open-shell coupled cluster method, or a restricted variant, that keeps the spin state clean across a broad set of radicals. The method must also give correct energies for reactions that break and form bonds, where spin contamination is most damaging.

A clean method would give chemists a radical energy they can trust without an extra spin check for every calculation.

## Why it matters

Chemists who model radical chain reactions, polymerisation or enzyme radicals need energies they can rank. On day one, a team comparing two radical pathways could use the method and know that a spin error is not the reason their ranking changed.

## The benchmark

Status: **needed**.

The harness uses a set of radicals and radical reactions with reference energies from published high-level calculations, generated before the method is frozen. A held-out set of molecules is chosen once by the benchmark keepers. It reports the expectation value of S-squared for each radical, the reaction energy error on the held-out set, and wall time on one 32-core CPU node.

## What exists today

Unrestricted open-shell coupled cluster is widely available and gives good energies for many radicals. Spin contamination is a known problem for stretched bonds and strongly polarized radicals, and standard fixes such as projection have limits. Restricted open-shell variants reduce the problem but are not always as accurate.

## Where to start

Start by measuring S-squared for a set of known radicals with the current unrestricted method, so the size of the problem is clear. Try a restricted open-shell reference with a spin-adapted coupled cluster ansatz. Test on stretched diatomics first, then on reactions with radical intermediates. Compare every new energy with the reference values before moving to held-out molecules.

## What counts

A submission meets the target if the held-out radicals show S-squared deviation at or below 0.01 and reaction energies within 1 kcal/mol. Partial credit goes to a clean method for diatomic radicals and to a diagnostic that flags spin contamination reliably.
