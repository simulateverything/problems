---
id: xas-multiplet-spectrum-simulator
title: A simulator for X-ray absorption spectra of transition-metal oxides
short: A simulator that predicts the X-ray absorption spectrum of a transition-metal compound from its local electron structure.
field: quantum-matter
tags:
- x-ray absorption
- multiplet
- transition metal oxides
- spectroscopy
- local electronic structure
difficulty: 38
benchmark: needed
status: open
reviewed: false
unlocks: Oxidation states and local symmetry in oxides could be read from measured spectra with a shared, tested model.
target:
- metric: Peak positions and relative intensities vs a reference multiplet calculation for a d⁴ and a d⁶ ion, max error
  goal: ≤ 50 meV in position, ≤ 5 % in intensity
- metric: Spectrum vs measured reference spectra of 5 standard oxides, agreement in peak assignment
  goal: ≥ 90 % of assignments agree with the published analyses
- metric: Wall time for a spectrum on one 8-core laptop CPU
  goal: ≤ 2 min
compute: Diagonalisation of local multiplet Hamiltonians, one per ion and symmetry, with a dipole transition sum. A laptop is enough.
starting_points:
- name: QuTiP
  url: https://qutip.org
  note: Python tools for diagonalising small quantum systems, a base for the local multiplet step.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In X-ray absorption, a core electron is lifted into an empty state, and the spectrum shows the energies of those states. For transition-metal oxides, the spectrum is shaped by many-electron effects inside the metal ion, called multiplets. Reading the spectrum well tells us the oxidation state and the symmetry around the ion.

Simulating these spectra needs a local multiplet Hamiltonian with the right symmetry, the core hole, and the dipole transitions. Simple band pictures miss the multiplet structure, and simple fits can assign the peaks wrongly.

The task is a simulator that takes an ion, its oxidation state and its local symmetry, and returns the absorption spectrum. It should match reference multiplet calculations and measured spectra of standard oxides.

## Why it matters

Chemists and materials scientists use these spectra to identify oxidation and coordination in oxides, including catalysts and batteries. A shared simulator makes those identifications reproducible.

## The benchmark

Status: **needed**.

Reference data come from reference multiplet calculations for a d4 and a d6 ion in octahedral symmetry, and from measured spectra of five standard oxides with published peak assignments. The benchmark uses ions and symmetries fixed after the simulator is frozen, and a second set of oxides held back for the final check. The harness reports the peak position and intensity errors, the assignment agreement, and the run time on one reference laptop.

## What exists today

Multiplet codes for transition-metal absorption spectra exist and are used by many groups, usually with local ionic models. Their input and assumptions vary, and results for the same spectrum can differ between codes. Shared test sets are limited.

## Where to start

- Reproduce the multiplet spectrum of a single d ion in octahedral symmetry, and check against a reference.
- Add the core hole and the dipole selection rules, and compare the intensities.
- Vary the symmetry and the oxidation state, and test the assignments.
- Compare with measured spectra of standard oxides.

## What counts

Meeting the peak and assignment targets on held-out oxides earns full credit. A simulator that matches the reference multiplets for one ion earns partial credit.
