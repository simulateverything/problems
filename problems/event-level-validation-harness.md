---
id: event-level-validation-harness
title: Automated validation harness for generator releases
short: A test suite that runs a generator on standard processes and compares its output with measured data, to catch regressions in each release.
field: particle
tags:
- validation
- event-generators
- regression-testing
- rivet
- benchmarking
difficulty: 15
benchmark: needed
status: open
reviewed: false
unlocks: Each new release of a generator could be checked the same way, so that changes in physics output are caught before they reach analyses.
target:
- metric: Fraction of standard measured distributions where the release and the previous release differ by more than the stated tolerance, without a documented reason
  goal: ≤ 1%
- metric: Reproduction of the χ² values of a published comparison for a reference generator on the same histograms, relative difference
  goal: ≤ 1%
- metric: Wall time for the full suite on 10⁶ events per process, one 64-core CPU node
  goal: ≤ 12 h
compute: Event generation for a set of standard processes, then histogram comparisons. Modest cost, dominated by generation.
starting_points:
- name: Rivet
  url: https://rivet.hepforge.org
  note: Analysis toolkit that compares generator output with measured distributions.
- name: Pythia
  url: https://pythia.org
  note: Generator often used as the test subject in release checks.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Event generators are updated often, and small changes in the code can shift the distributions that analyses use. Checking each release by hand against measured data is slow, and small regressions can go unnoticed. A validation harness runs the generator on a fixed set of processes and compares the output with a library of measured distributions, in the same way each time.

The main difficulty is in the choice of the set of processes and the tolerance for a change, which must be stated in advance. The harness has to handle changes in random seeds and in the structure of the output, and it has to be fast enough to run for every release.

The ask is a harness that runs standard processes, compares the output with measured distributions and with the previous release, and reports regressions with a clear rule for what counts as a change.

## Why it matters

Collaborations and generator authors use release checks to decide which versions to use for analyses. A shared harness makes these checks consistent and lets smaller groups test their own changes.

## The benchmark

Status: **needed**.

The benchmark uses a fixed set of standard processes and a published comparison of a reference generator with measured histograms from a public analysis library. The held-out part is a second generator version and a set of processes not included in development, chosen after the harness is frozen. The harness counts regressions against the previous release and checks that it reproduces the published χ² values. Reference hardware is one 64-core CPU node.

## What exists today

The Rivet toolkit and the public Monte Carlo validation pages compare generators with measured histograms, and they are used in most release checks. Regression testing against previous releases is done by several groups, but each uses its own choices of processes and tolerances. A shared, documented harness with stated rules for regressions is not yet standard.

## Where to start

Run the Rivet comparison for one simple process, such as Drell-Yan lepton pairs, and reproduce a published χ² value. Add a second process and a regression check against the previous release. Set the tolerance rule in advance, and measure how often it flags a change. Then add a held-out generator version and a new process.

## What counts

The harness meets the target when it reproduces the published χ² values and flags regressions according to the stated rule on the held-out release. Partial credit goes to a reproduced χ² for one process, and to a regression check that catches a deliberately introduced change.
