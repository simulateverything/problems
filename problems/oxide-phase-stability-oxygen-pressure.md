---
id: oxide-phase-stability-oxygen-pressure
title: Oxide phase boundaries as functions of temperature and oxygen pressure
short: A tool that predicts which oxide phases are stable across temperature and oxygen pressure, the conditions that set corrosion, catalysis and battery behaviour.
field: materials
tags:
- oxides
- phase-stability
- oxygen-chemical-potential
- thermodynamics
- ceramics
difficulty: 74
benchmark: needed
status: open
reviewed: false
unlocks: Engineers could predict which oxide forms on a metal or ceramic in a given furnace or fuel cell atmosphere, before running long corrosion tests.
target:
- metric: Share of 40 measured oxide phase boundaries in temperature and oxygen partial pressure that the tool reproduces within one order of magnitude in oxygen pressure
  goal: ≥ 80 %
- metric: Mean absolute error in formation energy of 50 oxides against high-accuracy reference values
  goal: ≤ 30 meV per atom
- metric: Wall time for a 50 × 50 grid over temperature and oxygen pressure for one oxide system, one 16-core CPU node
  goal: ≤ 10 min
compute: Mostly CPU time for the thermodynamic grid. The energies come from DFT for each oxide and from measured thermochemical tables, a modest number of calculations.
starting_points:
- name: Materials Project
  url: https://materialsproject.org
  note: A public source of computed oxide energies to start the thermodynamic model.
- name: pymatgen
  url: https://github.com/materialsproject/pymatgen
  note: Helps build oxide compositions and combine energies into phase stability maps.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Whether an oxide forms, decomposes or changes into another oxide depends on temperature and on the oxygen pressure around it. A metal in air, a cathode in a battery, and a catalyst in an exhaust stream all sit at different points on this map. Phase boundaries are often measured, but for new oxides or unusual atmospheres the data are missing, and the boundaries must be estimated.

This problem asks for a tool that takes the computed energies of a set of oxides and produces their stability boundaries as functions of temperature and oxygen pressure. It should reproduce measured boundaries for known systems and handle the oxygen chemical potential correctly, including the effect of vibrations at high temperature.

The difficulty is that small energy errors shift the boundaries a lot, and some oxides have energies that DFT itself gets wrong.

## Why it matters

Materials engineers choosing coatings, fuel-cell materials or catalysts need to know which oxide forms in the working atmosphere. On day one they would map the stable oxides of a candidate metal in the expected temperature and oxygen range.

## The benchmark

Status: **needed**.

Measured oxide phase boundaries for 40 systems come from published thermochemical data, and are used as the external reference. Oxide formation energies are compared with high-accuracy reference values for 50 oxides. The held-out set of 40 boundaries is kept by the benchmark keepers and revealed after the tool is frozen. Reference hardware is one 16-core CPU node, with DFT done separately.

## What exists today

Oxide stability maps are built in several thermochemistry codes, and computed energies are available for many oxides in public databases. Accuracy is limited by the DFT energies, which are known to be less reliable for some transition-metal oxides. Tools are rarely tested on a hidden set of measured boundaries, and vibrational corrections are often applied inconsistently.

## Where to start

Begin with one simple metal and its oxides, such as a copper or nickel system, and reproduce the measured boundary between metal and oxide. Add the vibrational contribution at high temperature, and check the effect. Extend to a second metal and to mixed oxides. Keep a table of the energy error for each oxide, so that the largest errors can be traced to specific compounds.

## What counts

A solution meets the target if the held-out boundaries are reproduced within one order of magnitude for at least 80 % of cases and the energy error goal holds, within the time limit. Partial credit goes to a tool that reproduces the boundaries for one metal family within the same tolerance.
