---
id: symmetry-aware-random-crystal-generator
title: A random crystal generator that respects space-group symmetry
short: A tool that proposes plausible starting crystals for a given composition, so a structure search does not begin from blank guesses.
field: materials
tags:
- crystal-structure-prediction
- symmetry
- space-groups
- random-structures
- search
difficulty: 18
benchmark: needed
status: open
reviewed: false
unlocks: A search for a new compound could start from thousands of valid, varied crystal candidates in minutes, with no human choosing the first guess.
target:
- metric: Share of generated structures that are valid (no atom overlaps, correct stoichiometry, a space group that the tool reports), for 20 chemical compositions
  goal: ≥ 99 %
- metric: Share of known binary and ternary crystal prototypes from a public database that the generator can reproduce within 20,000 attempts, measured on 100 test prototypes
  goal: ≥ 80 %
- metric: Time to produce 10,000 valid candidates for a 20-atom cell, one 16-core CPU node
  goal: ≤ 10 min
compute: 'Light: CPU time only, minutes per composition. The test prototypes come from a public database and need no new quantum calculations.'
starting_points:
- name: PyXtal
  url: https://github.com/MaterSim/PyXtal
  note: A Python package that generates random crystals with symmetry constraints, a good base to compare against.
- name: spglib
  url: https://github.com/spglib/spglib
  note: A standard library for finding and checking space-group symmetry.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Finding a new crystal often starts with a guess. The guess must have the right number of atoms, the right spacing between them, and a symmetry that a real crystal could have. Random placement of atoms almost always breaks one of these rules, while a fully hand-written guess needs an expert. A good generator sits between the two: it samples crystals that look physical, but still explores many shapes.

This problem asks for a generator that, given a chemical composition, produces a wide range of valid crystal candidates. Each candidate should follow a real space group and use sensible atom spacings. The generator should also be able to rebuild known crystal structures from a public database, so that its coverage can be checked.

The difficulty is making the sampling broad enough to find rare, complex arrangements, without wasting time on candidates that fail the basic physical checks.

## Why it matters

Teams searching for new battery or alloy compounds need a large and varied pool of starting structures for each composition. On day one they would generate candidates for a list of compositions, then pass the best of them to a cheap energy model or to DFT.

## The benchmark

Status: **needed**.

The validity check is run on 20 compositions chosen by the benchmark keepers, with a fixed random seed set. Coverage is measured by how many of 100 held-out crystal prototypes from a public database the generator can rebuild within a fixed number of attempts. The reference symmetry finder is spglib. The benchmark set of compositions and prototypes is fixed after the code is frozen. Reference hardware is one 16-core CPU node.

## What exists today

PyXtal and several other packages can generate symmetry-constrained random crystals, and they are already used in structure searches. Coverage of complex prototypes and the speed of generation for large cells vary between tools. A generator that is benchmarked on known crystals, with a reported validity rate across many compositions, is not yet a common standard.

## Where to start

Begin with the 20 simplest compositions, and write a validity checker first, using spglib to confirm the space group. Then sample Wyckoff positions and lattice parameters from a space group chosen at random, with a rule that rejects overlapping atoms. Measure the rebuild rate on a few dozen known prototypes, and tune the sampling where it fails. Keep a log of rejection reasons, since they show what to fix.

## What counts

A solution meets the target if all three goals hold on the benchmark sets. Partial credit goes to a generator that passes the validity goal for binary compositions, or to one that rebuilds at least half of the test prototypes.
