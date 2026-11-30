---
id: strongly-correlated-dft-transition-metal-oxides
title: Strong-correlation corrections for DFT on transition-metal oxides
short: A correction that lets standard density functional codes describe electrons that stay localized on metal atoms, as in many oxides.
field: chemistry
tags:
- strong correlation
- transition metal oxides
- dft+u
- localized electrons
- density functional theory
difficulty: 72
benchmark: needed
status: open
reviewed: false
unlocks: Materials and catalysis teams could describe reduced and oxidized metal sites in oxides with one standard functional and a correction whose error they can estimate.
target:
- metric: Mean absolute error in band gaps and reaction energies of held-out transition-metal oxide reactions versus high-accuracy reference values
  goal: ≤ 0.3 eV for gaps and ≤ 3 kcal/mol for reaction energies
- metric: Correct magnetic ground state for held-out oxides, compared with reference multireference or experimental data
  goal: ≥ 90% of cases
- metric: Wall time for one 100-atom oxide cluster single point, one 32-core CPU node
  goal: ≤ 12 h
compute: A few CPU-months to build and test the correction across oxide sets. High-accuracy reference data for oxides are the main cost.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: Open periodic density functional code that already supports a Hubbard-style correction to test against.
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open code for cluster models of oxides where multireference references can be generated.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In many transition-metal oxides, the d electrons stay close to individual metal atoms rather than spreading out. Standard density functionals spread them too far, which gives the wrong band gap, the wrong magnetic order and the wrong energy for reactions at the metal site. A common fix adds an on-site Hubbard term, but its strength is usually chosen by hand for each material.

The problem is to build a correction that describes localized d electrons in a general way, with a parameter set that does not need to be refitted for each oxide. The correction must give the right magnetic ground state and the right reaction energies on held-out oxides, and it must stay affordable for periodic cells of around 100 atoms.

A general correction would let materials and catalysis teams model many oxides without a tuning step for each one.

## Why it matters

Catalysis and battery researchers use oxides whose metal sites change oxidation state during reaction. On day one, a team studying a cobalt oxide catalyst could check whether a proposed reaction step is favourable with an energy they can defend.

## The benchmark

Status: **needed**.

Reference band gaps, reaction energies and magnetic states come from published high-accuracy and experimental data for a set of transition-metal oxides, collected before the correction is frozen. A held-out set of oxides is chosen once by the benchmark keepers, and their reference values come from multireference cluster calculations. The harness reports the errors and the magnetic state accuracy, and it times one 100-atom run on one 32-core CPU node.

## What exists today

Hubbard-corrected density functional codes are widely used for oxides and can give good band gaps when the parameter is tuned for the material. Hybrid functionals work well for some oxides but cost much more. Without tuning, errors of several tenths of an electronvolt and wrong magnetic states are common.

## Where to start

Start with a small set of oxides with known band gaps and magnetic orders. Compare a standard functional, a Hubbard-corrected functional with a tuned parameter, and a hybrid. Look for a rule that sets the correction from the local electronic structure rather than from a per-material fit. Test on held-out oxides and report the cases where the rule chooses the wrong magnetic state.

## What counts

A submission meets the target if held-out band gap errors are at or below 0.3 eV, reaction energy errors at or below 3 kcal/mol, at least 90% of magnetic ground states are correct, and a 100-atom cluster single point runs within 12 hours on one 32-core node. Partial credit goes to a correction that works for one oxide family and to a validated magnetic-state test.
