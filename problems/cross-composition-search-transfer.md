---
id: cross-composition-search-transfer
title: Transferring crystal search knowledge across compositions in one chemical system
short: A search that learns from the structures already found for some compositions, so it finds the stable structures of nearby compositions faster.
field: materials
tags:
- transfer-learning
- crystal-structure-prediction
- chemical-systems
- composition
- search
difficulty: 58
benchmark: needed
status: open
reviewed: false
unlocks: A search across a whole chemical system, such as all the lithium-metal oxides, could reuse what it learned about one composition when it moves to the next.
target:
- metric: Share of 40 compositions in one chemical system for which the search finds the reference lowest-energy structure, with transfer from neighbouring compositions
  goal: ≥ 75 %
- metric: Relaxation budget saved compared with running each composition from scratch, same method, same reference set
  goal: ≥ 50 % fewer relaxations
- metric: Energy gap to the reference for the compositions where the search misses, DFT level
  goal: ≤ 10 meV per atom
- metric: Wall time for the full chemical-system scan, one 64-core CPU node plus one H100 GPU for learned models, excluding DFT
  goal: ≤ 72 h
compute: Several thousand DFT relaxations across the system, a CPU cluster for those, and one GPU for the learned models.
starting_points:
- name: Materials Project
  url: https://materialsproject.org
  note: A large public database of known compositions and structures in many chemical systems, for training and checking.
- name: pymatgen
  url: https://github.com/materialsproject/pymatgen
  note: Helps to group compositions and compare structures within a chemical system.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A chemical system such as the lithium-iron-oxygen family contains dozens of compositions, each with its own energy landscape. Running a full search for each one is expensive, and most of the work is repeated, because neighbouring compositions tend to share structural motifs. A chemist sees this pattern, but a computer search usually does not use it.

This problem asks for a search that carries what it has learned from one composition to the next. The search should use the structures already found for nearby compositions to seed its population and to tune its choices. It should be tested on whole chemical systems, with a held-out set of compositions whose answers were hidden when the method was built.

The difficulty is avoiding negative transfer, where knowledge from one composition sends the search the wrong way for another.

## Why it matters

Groups mapping a whole family of compounds for a battery or ceramic need to find the stable compositions and their structures quickly. On day one they would scan a chemical system, identify the stable compositions, and send the most promising to experiment.

## The benchmark

Status: **needed**.

Chemical systems with known structures for many compositions are taken from a public database, and 40 compositions are held back by the benchmark keepers. The search is run with and without transfer, under the same budget and DFT settings, and the reference lowest-energy structures are used for scoring. The held-out compositions are revealed after the method is frozen. Reference hardware is one 64-core CPU node and one H100 GPU for learned models.

## What exists today

Searches are usually run one composition at a time, and recent work has begun to use data from known structures to guide new searches. Results from transfer across compositions are reported in a few studies, but the gains depend on the chemical system, and negative transfer is seldom quantified. A benchmarked, system-wide search with a fair saving measure is not yet common.

## Where to start

Pick one chemical system with many known compositions, and run a search for each composition from scratch to set the baseline. Then seed each new search with the best structures from the nearest composition already searched, and compare. Measure the saving in relaxations, and check each transferred structure for negative transfer. Keep a log of which transfers helped, so the rule can be refined.

## What counts

A solution meets the target if the held-out compositions meet the hit-rate goal with at least a 50 % saving in relaxations. Partial credit goes to a transfer method that gives the saving on a single chemical system, even without reaching the hit-rate goal.
