---
id: crystal-search-blind-test-harness
title: A blind-test harness for crystal structure search methods
short: A shared, fair test that scores any crystal structure search method on compounds whose answers were hidden until after the run.
field: materials
tags:
- crystal-structure-prediction
- benchmark
- blind-test
- structure-search
- validation
difficulty: 12
benchmark: needed
status: open
reviewed: false
unlocks: Structure-search methods could be ranked against one another fairly, so a user would know which method to trust for their kind of compound.
target:
- metric: Share of 40 hidden test compositions for which the harness reports the same lowest-energy structure as the reference search, using a fixed energy model
  goal: Reproduces the reference answer for ≥ 90 % of cases
- metric: 'Structure match tolerance: rate of false matches between two structures that differ in symmetry, on 500 pairs'
  goal: ≤ 1 %
- metric: Wall time to score one method on 40 compositions, one 32-core CPU node, excluding the search itself
  goal: ≤ 30 min
compute: CPU time only, under an hour per method. The harness scores results that others have produced, so it needs no new search.
starting_points:
- name: pymatgen
  url: https://github.com/materialsproject/pymatgen
  note: Includes a structure matcher that is a common starting point for comparing crystals.
- name: Materials Project
  url: https://materialsproject.org
  note: A public source of known structures and energies for building the test set.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many methods now claim to find the most stable crystal for a given composition. The claims are hard to compare, because each group tests on different compounds, uses different energy models, and reports results in different ways. A method that works well on one family may fail on another, and a reader cannot easily tell which.

This problem asks for a blind-test harness: a fixed set of hidden compounds, a fixed energy model, a fixed way of matching two crystal structures, and a standard report. A method is given the composition and returns its best structures. The harness then checks whether the lowest-energy answer matches the reference, and records how close the energies are.

The main difficulty is the matching step. Two structures can look alike but differ in a small detail, and the harness must treat that difference fairly.

## Why it matters

Developers of structure search methods, and groups choosing one of them for a real project, need an honest scorecard. On day one a group would run its own method through the harness and compare the result with published methods before committing to one.

## The benchmark

Status: **needed**.

The reference answers come from exhaustive or long searches on small cells, plus known structures from a public database for the test compositions. The energy model is fixed, and the test set of 40 compositions is held back by the benchmark keepers and revealed only after a method's answers are submitted. Structure matching is checked on 500 pairs of crystals known to be the same or different. Reference hardware is one 32-core CPU node.

## What exists today

Several structure search codes, including USPEX and CALYPSO, have published comparisons, and pymatgen offers a structure matcher. These comparisons are usually made by the authors of each method, on sets they chose, with different energy models. An independent, shared harness with a hidden test set is not yet common practice.

## Where to start

Pick 10 small compositions with known answers in a public database, and write the scoring code for the energy and the structure match. Check the matcher on pairs of structures you know are equal or different. Add an exhaustive small-cell reference for two or three compositions. Then grow the test set, and keep part of it hidden by storing the answers in a separate file that is not in the repository.

## What counts

A solution meets the target if the harness reproduces the reference answers for at least 90 % of the test set and the matcher has a false-match rate of at most 1 %. Partial credit goes to a harness that works for one composition family and matches the reference on at least 80 % of it.
