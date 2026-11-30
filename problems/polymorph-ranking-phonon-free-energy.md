---
id: polymorph-ranking-phonon-free-energy
title: Ranking crystal polymorphs by finite-temperature free energy
short: A tool that ranks several candidate crystal forms of one compound at real temperatures, where vibrations can change which form is most stable.
field: materials
tags:
- polymorphs
- free-energy
- phonons
- crystal-structure-prediction
- finite-temperature
difficulty: 64
benchmark: needed
status: open
reviewed: false
unlocks: A search's shortlist of similar crystal forms could be ordered by the form that is most stable at the temperature of use, not only at absolute zero.
target:
- metric: Ordering of 20 known polymorph pairs at 300 K, predicted against measured transition temperatures and known stability order
  goal: Correct ordering for ≥ 85 % of pairs
- metric: Free-energy difference between two polymorphs at 300 K, against high-accuracy reference values, mean absolute
  goal: ≤ 5 meV per atom
- metric: Wall time to rank four polymorphs of a 20-atom cell at 300 K, one 64-core CPU node with DFT phonons
  goal: ≤ 48 h
compute: Phonon calculations for each polymorph, a few hundred DFT relaxations and displaced-atom runs per form, on a CPU cluster.
starting_points:
- name: phonopy
  url: https://github.com/phonopy/phonopy
  note: Computes phonons from force calculations and gives vibrational free energies.
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: Provides the DFT forces and energies used in phonon calculations.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Two crystal forms of the same compound can differ by very little in energy at absolute zero, and the more stable one can change with temperature. Vibrations add free energy that depends on each form's phonons, and they can decide which form wins at the temperature of use. Ranking forms by their zero-temperature energy alone can therefore pick the wrong one.

This problem asks for a tool that takes a set of candidate polymorphs of one compound, computes their vibrational free energy with quantum-level forces, and ranks them at a given temperature. It should reproduce the known stability order and transition temperatures for pairs of polymorphs with measured data.

The difficulty is cost and accuracy. Phonons need many displaced-atom calculations, and small errors in the phonon energies can flip the ranking when two forms are close.

## Why it matters

Materials chemists and pharmaceutical-style crystal screening teams need to know which form will persist at storage or operating temperature. On day one they would use the ranking to pick the forms to study further from a set of candidates found by a search.

## The benchmark

Status: **needed**.

Known polymorph pairs with measured transition temperatures or established stability orders, from the scientific literature and public databases, are used as external checks. Free-energy differences are compared with high-accuracy reference values for a small set of cases where those are available. The held-out set of 20 pairs is kept by the benchmark keepers and revealed after the method is frozen. Reference hardware is one 64-core CPU node with DFT calculations.

## What exists today

Phonon codes such as phonopy and quasi-harmonic workflows are used widely to compute free energies of single crystals. Ranking several polymorphs with a shared protocol, and checking the ranking against measured transitions, is done case by case and is hard to compare. Anharmonic effects are often left out, and few studies report ranking accuracy across a held-out set.

## Where to start

Begin with one pair of polymorphs of a simple compound with a measured transition. Compute harmonic phonons for each form with a fixed displacement set, then the vibrational free energy at a few temperatures. Check the transition temperature against the measured value. Add a second pair, then the rest of the held-out set. Track which pairs are wrong and whether anharmonic effects might explain them.

## What counts

A solution meets the target if the held-out pairs are ordered correctly for at least 85 % of cases, and the free-energy difference goal holds on the reference set, all within the time limit. Partial credit goes to a method that gets the correct order for one chemical family of at least five pairs.
