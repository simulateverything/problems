---
id: molecular-crystal-lattice-dispersion-correction
title: Dispersion correction for molecular crystal lattice energies
short: A correction for the weak forces in molecular crystals, so that the energy of the packed solid can be predicted reliably.
field: chemistry
tags:
- molecular crystals
- lattice energy
- dispersion
- periodic dft
- polymorphism
difficulty: 58
benchmark: needed
status: open
reviewed: false
unlocks: Pharmaceutical teams could rank crystal forms of a drug by energy with a method they trust, before running costly crystallization experiments.
target:
- metric: Mean absolute error in lattice energies of held-out molecular crystals versus experimental sublimation enthalpy values, or CCSD(T)-based reference where available
  goal: ≤ 1.5 kJ/mol per molecule
- metric: Correct ranking of polymorphs by energy in held-out sets, compared with experimental stability order
  goal: ≥ 80% of pairs correctly ordered
- metric: Wall time for a single-point energy of a crystal cell with 200 atoms, one 32-core CPU node
  goal: ≤ 8 h
compute: A few CPU-months to fit and test the correction on crystal sets. Periodic calculations on large cells are the main cost per structure.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: Open periodic density functional code with dispersion corrections, a base for testing crystal energies.
- name: PySCF
  url: https://github.com/pyscf/pyscf
  note: Open code with periodic and molecular density functional routines for cross-checking.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Molecular crystals hold molecules together mainly through weak forces. Their energies decide which packed form, or polymorph, is most stable, and this matters for drugs and pigments, since different forms can have very different solubility. Standard density functional calculations often get the lattice energy wrong by several kJ/mol, which is enough to flip the ranking of polymorphs.

The problem is to build a dispersion correction for periodic molecular crystals that includes the many-body effects of neighbouring molecules and reproduces the lattice energies of held-out crystals. The correction must rank polymorphs of the same molecule in the right order, and it must stay affordable for cells of about 200 atoms.

A reliable correction would let a team compare candidate crystal forms before committing to experiments.

## Why it matters

Pharmaceutical solid-form scientists need to know which polymorph will persist during manufacture and storage. On day one, a team could compare the energies of several predicted forms of a candidate drug and decide which ones to test experimentally.

## The benchmark

Status: **needed**.

Reference lattice energies come from measured sublimation enthalpies and from published high-level calculations on molecular crystals, collected before the correction is frozen. A held-out set of crystals and polymorph pairs is chosen once by the benchmark keepers. The harness reports the lattice energy error and polymorph ordering on that set, and it times one 200-atom single point on one 32-core CPU node.

## What exists today

Pairwise dispersion corrections are standard and give useful lattice energies for many crystals. Many-body effects are often missed, and errors of several kJ/mol are common for flexible or hydrogen-bonded molecules. Polymorph ranking is often right only for pairs with a large energy gap.

## Where to start

Start with a set of molecular crystals with known sublimation enthalpies and fit the pairwise correction parameters to the lattice energies. Add a simple many-body term that depends on the local density around each molecule, and test whether it reduces the error on crystals not in the fit. Then evaluate polymorph pairs. Keep the correction's cost linear in the number of molecules.

## What counts

A submission meets the target if the held-out lattice energy errors are at or below 1.5 kJ/mol per molecule, at least 80% of polymorph pairs are ordered correctly, and a 200-atom point runs within 8 hours on one 32-core node. Partial credit goes to a correction that works for one class of crystals and to a validated timing on a large cell.
