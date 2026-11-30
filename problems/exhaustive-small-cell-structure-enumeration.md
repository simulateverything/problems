---
id: exhaustive-small-cell-structure-enumeration
title: Exhaustive enumeration of crystal structures in small cells as a reference
short: A complete list of the distinct arrangements in very small cells, used as a trusted yardstick for checking faster structure searches.
field: materials
tags:
- enumeration
- crystal-structure-prediction
- reference-data
- symmetry
- small-cells
difficulty: 33
benchmark: needed
status: open
reviewed: false
unlocks: Every structure search could be checked against a complete answer for small cells, so a method that misses the true minimum would be caught before it is trusted on large cells.
target:
- metric: 'Completeness: share of symmetry-distinct structures in test cells of up to 8 atoms that the enumerator produces, checked against an independent brute-force count on 20 compositions'
  goal: ≥ 99 %
- metric: Energy agreement with DFT relaxations of the 10 lowest enumerated structures per composition, mean absolute error
  goal: ≤ 5 meV per atom
- metric: Wall time to enumerate all structures for one 8-atom binary cell and pre-screen them with a cheap energy model, one 64-core CPU node
  goal: ≤ 1 h
compute: Mostly CPU time for enumeration. DFT relaxations of the lowest structures add a few hundred calculations per composition.
starting_points:
- name: spglib
  url: https://github.com/spglib/spglib
  note: Identifies space groups and symmetry-distinct arrangements, needed to remove duplicates.
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: Provides the DFT relaxations used to check the lowest enumerated structures.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A structure search is only as trustworthy as its check. For a small cell, it is possible in principle to list every distinct way of placing a few atoms in a symmetric crystal, and to relax them all. That complete list is the true answer for that cell, and it can be used to test a faster search method. In practice, the list grows quickly, and many arrangements are duplicates that differ only by a symmetry operation.

This problem asks for an enumerator that generates every symmetry-distinct arrangement for a small cell, removes duplicates reliably, and passes the results to a cheap energy model and then to DFT for the lowest ones. Its output should be trusted as a reference, so its completeness must be checked against an independent count.

The difficulty is making the enumeration complete without drowning in duplicates, and keeping it fast enough to run for many compositions.

## Why it matters

Developers of structure search methods need a complete reference to test against, and groups choosing a method need evidence that it finds the true minimum. On day one a developer would run the enumerator on a set of small cells and compare the results with their own search.

## The benchmark

Status: **needed**.

Completeness is checked on 20 compositions, against an independent brute-force count using a separate enumeration code. The lowest structures are checked by DFT relaxations with fixed settings, and the energies are compared with those of the enumerator's cheap model. A held-out set of 10 compositions with small cells is kept by the benchmark keepers and revealed after the enumerator is frozen. Reference hardware is one 64-core CPU node.

## What exists today

Several codes enumerate symmetric arrangements or generate random candidates for small cells, and some structure searches use exhaustive enumeration as a check. Published enumerations are often limited to a few compositions and seldom report completeness against an independent count. A shared, checked enumeration tool for small cells is not yet standard.

## Where to start

Begin with binary compositions of up to four atoms, and write an enumerator that walks over space groups and Wyckoff positions. Remove duplicates with a structure matcher. Check the count against a brute-force enumeration for each composition. Add the cheap energy model and then DFT for the lowest ten. Extend to eight atoms only once the small cases agree with the independent count.

## What counts

A solution meets the target if completeness is at least 99 %, energy error is within 5 meV per atom, and the time limit holds on the held-out compositions. Partial credit goes to an enumerator that is complete for cells of up to five atoms, or that matches the independent count for one chemical family.
