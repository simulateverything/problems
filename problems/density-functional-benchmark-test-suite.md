---
id: density-functional-benchmark-test-suite
title: Cross-code test suite for nuclear mean-field codes
short: A shared set of test problems that any nuclear mean-field code can run, to check that it gives the same answers as others.
field: nuclear
tags:
- benchmark
- mean-field
- density-functional
- reproducibility
- test-suite
difficulty: 18
benchmark: needed
status: open
reviewed: false
unlocks: Groups could see at a glance whether a new mean-field code agrees with established ones, which removes a common source of doubt in published results.
target:
- metric: Binding energies from a new code vs. the agreed reference values, for the test set of spherical and deformed nuclei
  goal: ≤ 10 keV
- metric: Wall time for the full test set, one 64-core CPU node
  goal: ≤ 4 hours
- metric: 'Test: the suite runs with a plain input file and produces a report in a fixed format'
  goal: Pass
compute: 'Modest: a set of mean-field runs on a CPU node for each code tested.'
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Several codes solve the mean-field equations for nuclei, and they are used for global predictions and for detailed studies. Their results should agree when they use the same functional, but small differences in grids, cutoffs and convergence rules often go unreported. A researcher comparing two codes can spend weeks finding out why results differ. The problem asks for an open test suite of a fixed set of nuclei and functionals, with reference values and a standard report, so that any code can be checked in a few hours. The suite should cover spherical and deformed nuclei, pairing, and the usual convergence checks.

## Why it matters

Developers of mean-field codes would use the suite to validate their work before publishing. On day one, a user runs it on their own code and sees which nuclei disagree with the references.

## The benchmark

Status: **needed**.

Reference values come from converged runs of two or more established codes on the same functional, for a fixed set of nuclei. The benchmark fixes the test set before the freeze, and adds a held-out set of nuclei and functionals, chosen by the benchmark keepers after the freeze, to check that the suite does not overfit. The harness reports differences in energies, radii and deformations, and the run time on one 64-core CPU node.

## What exists today

Some groups have published comparison tables for a few codes and functionals, and occasional code-comparison workshops have run tests. There is no standing, open test suite that anyone can run and that is updated with new codes. Results in the literature often do not state their grid spacing and convergence criteria in enough detail to be reproduced.

## Where to start

Choose one functional and a set of about twenty spherical nuclei, and compute their binding energies with two open codes. Record the grid, cutoff and convergence settings for each run. Find the differences, and fix the settings until the codes agree. Add deformed nuclei and pairing cases in the same way. Write a short input format and a report template, and test that a third code can run the suite unchanged.

## What counts

The target is met when a new code matches the references within 10 keV on the test set, the suite runs within four hours on one node, and the report format is followed. Partial credit goes to a suite for spherical nuclei with two codes agreeing, with the settings documented.
