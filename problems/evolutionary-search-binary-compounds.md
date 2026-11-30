---
id: evolutionary-search-binary-compounds
title: Evolutionary crystal search for binary compounds with DFT-level energies
short: A global search that evolves candidate crystals for a two-element compound, so the most stable arrangement is found without a human guessing it.
field: materials
tags:
- evolutionary-algorithm
- crystal-structure-prediction
- binary-compounds
- global-optimisation
- dft
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: New binary compounds for batteries or hard coatings could be searched across composition in weeks, with each predicted structure ready for experiment or a closer study.
target:
- metric: Share of 30 known binary compounds with a fixed composition for which the search finds the experimentally known lowest-energy structure, against the measured structure
  goal: ≥ 80 %
- metric: Energy difference between the predicted and the reference lowest-energy structure, for 30 compounds with known answers
  goal: ≤ 5 meV per atom for ≥ 80 % of them
- metric: Wall time to search one composition with up to 20 atoms per cell, using one 64-core CPU node with DFT relaxations
  goal: ≤ 72 h
compute: Dominated by DFT relaxations, several thousand per composition. Plan on a CPU cluster for a few days per composition.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: A DFT code that performs the relaxations for each candidate.
- name: ASE
  url: https://wiki.fysik.dtu.dk/ase/
  note: A Python toolkit for handling candidate crystals and running calculations in a loop.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A compound can form many crystal arrangements, and the stable one is often not the one a chemist would guess. Evolutionary search starts from a population of random crystals, relaxes them to their nearest energy minimum, keeps the most stable, and combines their features to make new ones. Repeated over many generations, the population can find the lowest-energy structure.

This problem asks for a search tool that works on two-element compounds at a fixed composition, using DFT-level energies. It should find the known lowest-energy structure for a set of binary compounds with known answers, and report its energy gap to the reference when it misses.

The hard part is cost. Each candidate needs a quantum relaxation, so the search must make few, well-chosen evaluations, and must avoid getting stuck on a family of similar structures.

## Why it matters

Researchers looking for stable new binary phases, such as a new oxide or intermetallic for a battery or coating, need a list of candidate structures they can trust. On day one they would run the search for a composition of interest and pass the best structures to experiment or a finer study.

## The benchmark

Status: **needed**.

The benchmark uses 30 binary compounds whose lowest-energy structures are known from measurement or a published database, with the DFT settings fixed in advance. Each search is run with a fixed budget of relaxations and a set of random seeds, and the benchmark keepers hold back 10 compounds that are revealed only after the method is frozen. The score counts how often the known structure is found and the energy gap otherwise. Reference hardware is one 64-core CPU node.

## What exists today

Evolutionary and random-sampling crystal search codes, such as USPEX and CALYPSO, have found many stable compounds, and PyXtal supports related sampling. Their results depend strongly on the search budget and on the chemistry, and published comparisons are often made on sets chosen by the authors. A shared, held-out benchmark for binary compounds at a fixed composition is still needed.

## Where to start

Begin with five binary compounds whose answers are well known, and set a small relaxation budget. Implement a population of random symmetric crystals with a simple crossover and mutation operator. Keep the best structures across generations and remove duplicates with a structure matcher. Increase the budget only for the compounds that the search misses. Record every relaxation so the results can be reproduced.

## What counts

A solution meets the target if the search finds the known structure for at least 80 % of the 30 compounds within the time limit, with energy gaps below 5 meV per atom in those cases. Partial credit goes to a search that succeeds for at least 10 of the 30 compounds, or that reports energy gaps for all 30 within the budget.
