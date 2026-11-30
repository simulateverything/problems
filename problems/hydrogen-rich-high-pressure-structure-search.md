---
id: hydrogen-rich-high-pressure-structure-search
title: Crystal structure search for hydrogen-rich compounds at high pressure
short: A search for the stable crystal arrangements of hydrogen-rich compounds under very high pressure, where simple guesses usually fail.
field: materials
tags:
- high-pressure
- hydrogen-rich
- crystal-structure-prediction
- superhydrides
- dft
difficulty: 80
benchmark: needed
status: open
reviewed: false
unlocks: Candidate high-pressure hydrogen compounds could be screened by computer before a costly diamond-anvil experiment, cutting the number of dead ends.
target:
- metric: Energy difference from DFT reference lowest-energy structures, for 15 hydrogen-rich compounds at pressures of 100 GPa and above, using the same functional and settings
  goal: ≤ 10 meV per atom for ≥ 80 % of cases
- metric: Share of the 15 reference compounds for which the search finds the reference lowest-energy structure within the budget
  goal: ≥ 70 %
- metric: Wall time to search one composition at a fixed pressure with up to 24 atoms per cell, one 64-core CPU node with DFT relaxations
  goal: ≤ 96 h
compute: Many DFT relaxations at high pressure, each costly. Plan for a CPU cluster running several days per composition.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: A DFT code that handles relaxations under applied pressure.
- name: PyXtal
  url: https://github.com/MaterSim/PyXtal
  note: Generates symmetric random candidates to start a search.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Under extreme pressure, hydrogen-rich compounds can form crystals with unusual bonding, and some have been proposed as high-temperature superconductors. Many predicted structures have not been checked, and some experimental claims are disputed. Searching for these structures is hard, because the energy landscape has many close-by arrangements, and each relaxation costs much more than at ambient pressure.

This problem asks for a search tool that finds the lowest-energy crystal of a hydrogen-rich compound at a fixed high pressure. It should be checked against a set of compounds where the DFT lowest-energy structure is already known, and its energies compared with those reference answers. Experimental claims are not used as the target, because they are disputed in places.

The difficulty is combining an efficient search with enough accuracy at high pressure, where small errors in the energy can change the ranking of close structures.

## Why it matters

Researchers planning high-pressure experiments need a short list of likely crystal structures before they spend time in a diamond-anvil cell. On day one they would run the search at the pressure of a planned experiment and pass the top structures to a finer calculation.

## The benchmark

Status: **needed**.

The 15 reference compounds use lowest-energy structures from published DFT searches, with one functional and settings fixed in advance. Experimental results are reported as context but are not used for scoring. The held-out set of compounds and pressures is kept by the benchmark keepers and revealed after the method is frozen. Reference hardware is one 64-core CPU node with DFT calculations.

## What exists today

Structure search codes such as USPEX and CALYPSO have predicted many high-pressure hydrogen-rich structures, and several studies have reported good agreement with experiments in some cases. Reference structures and settings differ between studies, and some predicted phases remain disputed. A search benchmark with fixed reference answers and a held-out set is not yet established.

## Where to start

Begin with one hydrogen-rich compound at one pressure, using the reference settings from a published study. Build a random-sampling baseline with symmetric candidates, and measure how many relaxations it takes to find the reference structure. Add a simple evolutionary step and compare. Only then extend to other pressures and compositions. Keep a complete record of every relaxation, since the energy differences near the top of the ranking are small.

## What counts

A solution meets the target if the energy and hit-rate goals hold on the held-out set within the time limit. Partial credit goes to a search that finds the reference structure for at least three of the 15 compounds at one pressure.
