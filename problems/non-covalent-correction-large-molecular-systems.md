---
id: non-covalent-correction-large-molecular-systems
title: Accurate non-covalent interactions for large molecular systems
short: A cheap way to include the weak forces that hold molecules together, accurate enough for large protein and drug systems.
field: chemistry
tags:
- non-covalent interactions
- dispersion
- density functional theory
- drug design
- protein ligand
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Binding and stacking energies for drug-sized molecules could be estimated with a fast and reliable method, instead of a heavy calculation or a crude force field.
target:
- metric: Mean absolute error in interaction energies of held-out dimers and small complexes versus CCSD(T) at the complete basis set limit
  goal: ≤ 0.3 kcal/mol
- metric: Wall time for a 300-atom complex single point, one 32-core CPU node
  goal: ≤ 30 min
- metric: Error in ranking of binding energies across a held-out set of drug-like ligand-fragment pairs, compared with a high-level reference
  goal: Spearman rank correlation ≥ 0.9
compute: A few CPU-weeks to fit and test the correction. Test calculations on large complexes are the main cost, and each takes under an hour on one node.
starting_points:
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open code that runs density functional calculations with dispersion corrections and can host a new term.
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: Open code with dispersion correction options, useful for comparing the same physics in a different setting.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many molecules stick together through weak forces such as dispersion, which come from electrons in one molecule responding to those in another. Standard density functional methods often miss these forces, and adding a correction usually helps but still leaves errors that matter for drug-sized complexes.

The problem is to build a correction for the weak forces that is accurate across a broad range of non-covalent interactions, including stacking, hydrogen bonds and mixed contacts, and that stays cheap enough for complexes of 300 atoms or more. It must also rank binding energies in the right order for held-out molecules, not just reproduce the energies of simple dimers.

A correction with these properties would let a computational chemist estimate binding for real drug targets in an afternoon.

## Why it matters

Drug discovery teams use binding energy estimates to decide which candidate molecules to make and test. On day one, a team could rank a set of ligands for a pocket and send the top few to synthesis, with a physics-based estimate instead of only a docking score.

## The benchmark

Status: **needed**.

Reference interaction energies come from complete basis set CCSD(T) published for small dimers and fragments, generated before the correction is frozen. A held-out set of drug-like ligand and fragment pairs is chosen once by the benchmark keepers, with reference energies from high-level calculations. The harness reports the dimer error, the time for a 300-atom complex on one 32-core CPU node, and the rank correlation for the held-out set.

## What exists today

Dispersion corrections are standard in most density functional codes, and they give good energies for many simple complexes. Errors of several tenths of a kcal/mol remain for stacked and charged systems, and the rank order of ligand binding can still be wrong. Docking scores are cheaper but much less accurate.

## Where to start

Begin with the S22-style dimer benchmark to calibrate the correction on small complexes. Add a term that depends on the local environment of each atom and fit it by least squares to reference interaction energies. Test on fragments of known drugs, then rank a held-out set of ligands. Keep the correction simple enough that the cost per atom stays linear.

## What counts

A submission meets the target if held-out dimer errors are at or below 0.3 kcal/mol, a 300-atom complex runs within 30 minutes on one 32-core node, and the ranking correlation reaches 0.9. Partial credit goes to a correction that passes the dimer test and to a validated timing on a 300-atom system.
