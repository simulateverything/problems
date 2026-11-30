---
id: automatic-active-spaces-transition-metal-casscf
title: Automatic active-space choice for transition-metal complexes
short: A method that picks the right orbitals to treat with care, so multireference calculations on metal complexes need no expert guesswork.
field: chemistry
tags:
- active space
- casscf
- transition metals
- multireference
- automation
difficulty: 65
benchmark: needed
status: open
reviewed: false
unlocks: Anyone could run a multireference calculation on a new metal complex without first learning which orbitals to include, which is now the main barrier.
target:
- metric: Fraction of held-out transition-metal complexes for which the automatic active space gives the same lowest spin state and ordering of low-lying states as an expert-chosen active space
  goal: ≥ 85% of complexes
- metric: Spin-state energy gap error versus expert-chosen active space, on held-out complexes of first-row transition metals
  goal: ≤ 3 kcal/mol
- metric: Wall time for one 50-atom complex with the automatic choice, one 32-core CPU node
  goal: ≤ 48 h
compute: Many CPU-weeks to test selection rules across a benchmark set, since each complex needs several multireference runs. The selection itself is cheap compared with the calculation.
starting_points:
- name: OpenMolcas
  url: https://gitlab.com/Molcas/OpenMolcas
  note: Open multireference code that runs the calculations used to check any active-space choice.
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open code with active-space tools that can prototype a selection step.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Multireference methods treat a small set of important orbitals, the active space, with full care and the rest approximately. For transition-metal complexes the right active space is hard to choose: it must include the metal d orbitals and the ligand orbitals that bond to them, and the choice changes the answer.

The problem is to write a method that chooses the active space automatically for a given complex, using only its structure and charge. The choice must give the same low-lying spin states and their ordering as a careful expert choice, across a broad set of complexes that the method was not tuned on.

An automatic choice would let inorganic chemists explore many complexes without first becoming specialists in active-space selection.

## Why it matters

Catalyst designers working on iron, cobalt or manganese complexes need to know which spin state is lowest. On day one, a team screening a series of cobalt catalysts could rank their spin states without a separate expert study for each one.

## The benchmark

Status: **needed**.

Reference answers come from expert-chosen active spaces on a set of transition-metal complexes, with their spin-state orderings published before the method is frozen. A held-out set of complexes is chosen once by the benchmark keepers and never used to tune the selection rule. The harness compares spin-state orderings and energy gaps on that set, and it times runs on one 32-core CPU node.

## What exists today

Some tools choose active spaces from simple rules, such as counting valence electrons, and some use orbital entanglement measures from density matrix renormalization group work. These give reasonable answers for simple complexes but often miss important orbitals in crowded ligand fields. Expert choice remains the most reliable route.

## Where to start

Collect a set of complexes with expert-chosen active spaces and record which orbitals each choice includes. Compare simple rules, such as orbitals within a fixed energy window of the frontier, against the expert sets. Add an entanglement or occupation criterion and tune it only on the training complexes. Test the final rule on held-out complexes, and report the cases where it fails.

## What counts

A submission meets the target if at least 85% of held-out complexes give the expert spin-state ordering with energy gaps within 3 kcal/mol, and a 50-atom complex runs within 48 hours on one 32-core node. Partial credit goes to a rule that works on one metal row and to a documented list of failure cases with reasons.
