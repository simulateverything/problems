---
id: measured-phase-diagram-benchmark-set
title: A curated benchmark of measured binary phase diagrams
short: A shared set of well-measured metal and ceramic phase diagrams that any phase-prediction tool can be scored against.
field: materials
tags:
- phase-diagrams
- benchmark
- calphad
- alloys
- experimental-data
difficulty: 14
benchmark: needed
status: open
reviewed: false
unlocks: Phase-prediction tools could be compared on equal terms, and a user would know in advance how far a given tool can be trusted for their alloy system.
target:
- metric: 'Completeness: share of 60 binary systems with at least one critically reviewed experimental phase diagram in the set, with each entry traceable to its source'
  goal: ≥ 95 %
- metric: 'Consistency check: share of entries whose phase boundaries pass an automatic test for the Gibbs phase rule and lever rule, on the full set'
  goal: 100 %
- metric: 'Pass/fail: the set is released in a machine-readable format with a loader that reads every entry'
  goal: Pass
compute: 'Light: data curation and scripting on one laptop CPU. The main effort is careful reading of published diagrams.'
starting_points:
- name: pycalphad
  url: https://github.com/pycalphad/pycalphad
  note: Python tools for reading and computing CALPHAD phase equilibria, useful for the consistency checks.
- name: Materials Project
  url: https://materialsproject.org
  note: Provides computed phase data that can be compared with the measured entries.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A phase diagram shows which phases a mixture forms at each temperature and composition. For metals and ceramics, these diagrams are measured with careful experiments, and many have been reviewed and published. Tools that predict phase diagrams are developed and compared against them. The comparison is only as good as the reference, and the reference is scattered across journals, with different quality and conventions.

This problem asks for a curated, machine-readable set of measured binary phase diagrams, with each boundary traced to its source. Each entry should be checked for basic consistency, such as the phase rule, and the set should load into standard software without manual editing.

The difficulty is not technical. It is in reading sources carefully, recording uncertainty, and resolving conflicts between measurements.

## Why it matters

Developers of phase-prediction software and metallurgists choosing a model both need trusted reference diagrams. On day one a developer would score a new tool on the set, and a materials engineer would check a predicted diagram against the entries for similar systems.

## The benchmark

Status: **needed**.

The set is built from critically reviewed diagrams in the scientific literature, and each entry records its source, its uncertainty and any conflicting data. Consistency is tested with automatic checks on the phase rule and lever rule. A held-out set of 10 systems is kept by the benchmark keepers, and tools are scored on it without seeing its entries. Reference hardware is a laptop CPU.

## What exists today

Published reviews of binary phase diagrams exist, and several databases collect them. Few are released in a machine-readable form that software can read directly, and conventions for uncertainty and for conflicting measurements differ. Tools are often tested only on their authors' chosen systems.

## Where to start

Choose ten well-known binary systems, such as copper-zinc and iron-carbon, and encode their boundaries in a simple table with source and uncertainty for each point. Write the consistency checks. Load the entries into pycalphad to confirm that they read correctly. Then grow the set system by system, and record every conflict between sources in a separate column rather than choosing silently.

## What counts

A solution meets the target if at least 95 % of 60 systems are covered with sourced entries, all entries pass the consistency checks, and the set loads without edits. Partial credit goes to a set of at least 20 systems that meets the consistency and loading goals.
