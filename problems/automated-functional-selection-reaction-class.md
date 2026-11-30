---
id: automated-functional-selection-reaction-class
title: Automatic choice of density functional for a reaction class
short: A method that picks a density functional for a given type of reaction and reports how confident it is in that choice.
field: chemistry
tags:
- density functional theory
- functional selection
- benchmarking
- reaction classes
- uncertainty
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: A researcher could choose a sensible functional for a new reaction type with a calibrated error estimate, rather than trying several at random.
target:
- metric: Mean absolute error in reaction barriers of held-out reactions, for the functional chosen by the method, versus CCSD(T) reference barriers
  goal: ≤ 2 kcal/mol
- metric: 'Calibration: fraction of held-out reactions where the method''s stated error bar contains the true error'
  goal: ≥ 90%
- metric: Wall time to select a functional for one new reaction class with 30 reference calculations, one 32-core CPU node
  goal: ≤ 3 days
compute: A few CPU-weeks to build the reference set for each class and to run the selection. Reference coupled cluster calculations dominate the cost.
starting_points:
- name: Psi4
  url: https://github.com/psi4/psi4
  note: Open code with many density functionals and coupled cluster references to build the selection on.
- name: Libxc
  url: https://gitlab.com/libxc/libxc
  note: Library of functionals that can be swapped in a single workflow.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many density functionals exist, and each is best for some kinds of chemistry and worse for others. Choosing one for a new reaction type usually means trying a few and comparing with a reference, which needs expertise and a reference set that the chemist may not have.

The problem is to build a method that takes a small set of reference calculations for a reaction class and chooses the functional most likely to be accurate for the rest of that class. The method must also say how large its error is likely to be, and that error bar must be calibrated on held-out reactions, not just on the set used to choose.

A reliable choice with an error bar would let a chemist work in a new area with a clear idea of how far to trust the numbers.

## Why it matters

Chemists who move into a new reaction class, such as a new catalyst family, need to pick a functional before they can screen anything. On day one, a team could run thirty reference calculations, choose a functional with a stated error bar, and start screening the rest of the family.

## The benchmark

Status: **needed**.

Reference barriers come from published coupled cluster calculations for a set of reaction classes, collected before the selection rule is frozen. A held-out set of reactions from each class is chosen once by the benchmark keepers. The harness reports the barrier error of the chosen functional, the coverage of the stated error bars on that set, and the wall time for a selection on one 32-core CPU node.

## What exists today

Benchmark suites exist for many functionals, and they show that no single functional works for every class. Selection is usually done by hand from published rankings, which may not match the chemistry of a new class. Automatic procedures have been proposed but rarely give calibrated error estimates.

## Where to start

Gather a set of reaction classes with published reference barriers and rank a few popular functionals on each. Build a simple selection rule that uses a small subset of reactions to pick the best functional. Measure how well the chosen functional performs on the rest of the class, and fit the error bar on a separate calibration set. Freeze the rule before testing on held-out classes.

## What counts

A submission meets the target if the chosen functional has barrier errors at or below 2 kcal/mol on held-out reactions, the stated error bars cover at least 90% of them, and a selection takes under 3 days on one 32-core node. Partial credit goes to a rule that works on one reaction class and to a validated error bar on a held-out set.
