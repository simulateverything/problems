---
id: open-source-ecp-heavy-elements
title: Effective core potentials for heavy elements, fitted to relativistic data
short: Simplified descriptions of the inner electrons of heavy atoms, fitted so that chemistry calculations stay accurate and cheap.
field: chemistry
tags:
- pseudopotentials
- relativistic effects
- heavy elements
- basis sets
- fitting
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Calculations on molecules with heavy metals or lanthanides could run without a costly all-electron treatment, opening up catalyst and materials design for those elements.
target:
- metric: Mean absolute error in bond lengths and atomization energies versus four-component relativistic all-electron reference calculations, on a held-out set of diatomics and small hydrides across the element group
  goal: ≤ 0.02 Å and ≤ 2 kcal/mol
- metric: 'Coverage: fraction of elements in the target group (period 6 main-group and transition metals) for which a potential passes the test'
  goal: ≥ 90% of elements
- metric: Wall time for one 100-atom molecule single-point energy, one 16-core CPU node, using the fitted potential
  goal: ≤ 1 h
compute: A few CPU-weeks to generate reference all-electron data and fit each potential, then a test campaign. Relativistic all-electron references are the most expensive input.
starting_points:
- name: DIRAC
  url: https://diracprogram.org
  note: Open four-component relativistic code, a source of the reference data the fit needs.
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open code that can run the fitted potentials in standard calculations for testing.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Heavy atoms such as gold, lead or lanthanum have inner electrons that move close to the speed of light. Their behaviour depends on relativity, and a full relativistic calculation on every electron is expensive. A common shortcut is an effective core potential, which replaces the inner electrons with a fitted function and only treats the outer, chemically active electrons explicitly.

The problem is to produce a set of such potentials for the heavy elements that a chemist can use with standard basis sets. Each potential must reproduce the reference relativistic results for bond lengths and energies on molecules it has not been fitted to.

The result would let researchers study heavy-element catalysts and materials with calculations that are close to full relativistic accuracy at a fraction of the cost.

## Why it matters

Organometallic and materials chemists who work with heavy metals need reliable core potentials before they can run any calculation. On day one a group making a new gold catalyst could use an open set to model its reaction without building their own fit.

## The benchmark

Status: **needed**.

Reference values come from four-component relativistic all-electron calculations that are generated before the fits begin, using public settings. A held-out set of diatomic and small hydride molecules is chosen once by the benchmark keepers and never shown to the fitting process. The harness reports bond length and energy errors on that set, and it times a 100-atom calculation on one 16-core CPU node.

## What exists today

Widely used sets of core potentials cover most of the periodic table, and the main groups have been checked in detail. Errors for heavy transition metals and lanthanides are larger and less consistent across codes. Some potentials are tied to particular basis sets, so switching codes can change the answer.

## Where to start

Generate a small set of relativistic reference data for one element group first. Fit the potential radial functions by least squares against energies and bond lengths, then test on diatomics. Extend the fit to a second group and compare against the held-out set. Document every choice of basis and fitting target so the potentials can be reproduced.

## What counts

A submission meets the target if at least 90% of the chosen elements pass the held-out accuracy test and the 100-atom run takes under an hour on one 16-core node. Partial credit goes to a validated potential for one element group and to a reproducible fitting script with its reference data.
