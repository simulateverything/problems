---
id: prototype-substitution-crystal-guesses
title: Prototype substitution for crystal structure guesses
short: A tool that takes known crystal templates and swaps in new chemical elements to produce likely structures for an unknown compound.
field: materials
tags:
- crystal-structure-prediction
- prototypes
- chemical-substitution
- crystals
- screening
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: A chemist could list the crystal structures most likely to hold a new compound, based on known families, before running any search or calculation.
target:
- metric: Share of known compounds in a held-out set whose true structure appears in the top 10 substituted candidates, for compounds of two to four elements
  goal: ≥ 60 %
- metric: Energy error of the top-ranked substituted structure against DFT after relaxation, for 100 held-out compounds, mean absolute
  goal: ≤ 0.1 eV per atom
- metric: Wall time to produce ranked candidates for one composition, one 16-core CPU node
  goal: ≤ 2 min
compute: CPU time for ranking, plus DFT relaxations of the top candidates, around a few dozen per composition.
starting_points:
- name: pymatgen
  url: https://github.com/materialsproject/pymatgen
  note: Includes tools for substitution and comparing crystal structures.
- name: Materials Project
  url: https://materialsproject.org
  note: A source of known structures that can serve as prototypes and as held-out test cases.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most known crystals belong to a few hundred structural families, and many new compounds share a family with an old one. A chemist often starts a search by asking which known structure a new compound could copy, then swapping in elements of similar size and charge. This is quick, but the choice depends on experience, and the list of possible swaps grows fast.

This problem asks for a tool that takes a library of known crystals, proposes substitutions for a given new composition, relaxes the most promising candidates with an energy model, and ranks them. The ranking should use simple chemical rules, such as size and electronegativity, and be scored on held-out compounds whose true structures were hidden during tuning.

The hard part is ranking. Many substitutions look reasonable, and only a few give a low-energy crystal.

## Why it matters

Materials chemists proposing a new ceramic or intermetallic need a shortlist of structures to test. On day one they would run the tool for a composition, check the top ten candidates, and send the best to a full structure search.

## The benchmark

Status: **needed**.

Held-out compounds with known structures are taken from a public database, grouped by number of elements, and their true structures are hidden during tuning. The main score counts how often the true structure appears among the top ten candidates. Energies come from DFT relaxations of the top candidates with fixed settings. The benchmark keepers hold the held-out set, which is released after the ranking method is frozen.

## What exists today

Substitution-based prediction is used in many materials databases and in pymatgen's tools, which can generate and rank substituted structures. Published accuracy is usually shown on a chosen family, and few tools report the share of held-out compounds whose true structure is found. A ranked, benchmarked substitution tool for multi-element compounds is not yet a common standard.

## Where to start

Build a library of a few hundred prototypes from a public database, and test simple substitutions on binary compounds with known answers. Score each substitution with a size and electronegativity rule, then try a learned ranking on part of the data. Relax the top candidates with DFT for a few compounds, and compare the rule and the learned ranking. Keep the held-out set aside until the method is fixed.

## What counts

A solution meets the target if the top-ten hit rate and the energy error both reach their goals on the held-out set within the time limit. Partial credit goes to a tool that meets the hit-rate goal for binary compounds only.
