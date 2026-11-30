---
id: spin-orbit-coupled-cluster-heavy-molecules
title: Spin-orbit coupled cluster for heavy-element molecules
short: A coupled cluster method that includes the effect of relativity on electron spin, for molecules that contain heavy atoms.
field: chemistry
tags:
- spin-orbit coupling
- coupled cluster
- relativistic
- heavy elements
- electronic structure
difficulty: 75
benchmark: needed
status: open
reviewed: false
unlocks: Energies of heavy-element compounds, such as those with iodine, lead or uranium, could include spin-orbit effects at coupled cluster quality instead of a rough correction.
target:
- metric: Mean absolute error in spin-orbit splittings of heavy atoms and diatomic molecules versus experimental values, on a held-out set
  goal: ≤ 0.1 eV, or within the experimental uncertainty if larger
- metric: Mean absolute error in bond energies of held-out heavy-element molecules versus a four-component relativistic coupled cluster reference
  goal: ≤ 2 kcal/mol
- metric: Wall time for one 15-atom heavy-element molecule, one 32-core CPU node
  goal: ≤ 24 h
compute: A few CPU-months to implement the spin-orbit terms and test them. Reference calculations with four-component methods are expensive for each molecule.
starting_points:
- name: DIRAC
  url: https://diracprogram.org
  note: Open four-component relativistic code, which supplies the reference calculations.
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open code with coupled cluster and relativistic tools that can be extended.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In heavy atoms the electrons move fast enough that relativity changes their energies noticeably. One effect is spin-orbit coupling, which splits energy levels depending on how the electron spin and orbital motion interact. Chemists often treat this with a rough correction added after an ordinary calculation, which can miss the interplay with electron correlation.

The problem is to build a coupled cluster method that includes spin-orbit coupling directly, so that the electron correlation and the spin-orbit effects are treated together. The method must reproduce measured splittings for heavy atoms and give reliable bond energies for molecules that contain them.

With such a method, researchers could model heavy-element chemistry with fewer ad hoc corrections.

## Why it matters

Chemists who study heavy-element catalysts, lanthanide and actinide compounds, and photochemistry of iodine-containing molecules need spin-orbit effects to get the right answer. On day one, a team could check whether a heavy-atom spin state is the one that drives a reaction.

## The benchmark

Status: **needed**.

Reference data come from measured spin-orbit splittings of atoms and simple diatomics, and from four-component relativistic coupled cluster results on small heavy-element molecules. A held-out set of molecules is chosen once by the benchmark keepers before the method is frozen. The harness reports splitting errors against experiment and bond energy errors against the reference, with timing on one 32-core CPU node.

## What exists today

Two-component and four-component relativistic methods exist in several codes. Four-component coupled cluster is accurate but costly, and it is mostly limited to small molecules. Spin-orbit corrections are often added after a non-relativistic calculation, and their accuracy depends on the molecule and the level of correlation treated.

## Where to start

Begin with atoms and diatomic molecules that have known spin-orbit splittings, and test a simple coupled cluster with a one-electron spin-orbit operator. Add the two-electron spin-orbit terms and check the change in the splittings. Then move to molecules with reference four-component energies. Track the cost of each term and drop those that do not change the answer.

## What counts

A submission meets the target if splitting errors are within the experimental uncertainty or 0.1 eV, bond energies are within 2 kcal/mol of the reference, and a 15-atom molecule runs within 24 hours on one 32-core node. Partial credit goes to a correct method for atoms and to validated splittings for diatomic molecules.
