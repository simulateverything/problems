---
id: exfor-consistency-checker-library
title: Automatic consistency checker for evaluated libraries
short: A tool that compares an evaluated nuclear data library against measured reaction data and flags values that disagree.
field: nuclear
tags:
- nuclear-data
- evaluation
- exfor
- validation
- cross-sections
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: Each new library release could be checked against the full set of measurements in minutes, which catches errors before they reach users.
target:
- metric: Flagged discrepancies that are confirmed as real when a human checks them, held-out evaluations
  goal: ≥ 90% precision
- metric: Wall time for checking one complete evaluation of one target nucleus against its measurements, one laptop CPU
  goal: ≤ 5 min
- metric: 'Test: the tool reproduces the known discrepancies from a published validation report'
  goal: Pass
compute: 'Light: comparisons of curves and their uncertainties, on a laptop CPU. Needs an evaluated library and a compiled set of measurements.'
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Evaluated nuclear data libraries are large, and each release changes thousands of cross sections. Errors can creep in when an evaluation is updated, and they are often caught late, by users. Checking a new evaluation against the measurements by hand is slow. The compiled experimental database of nuclear reactions gives a common source of measured data, but matching the entries and their uncertainties to an evaluation takes care. The problem asks for an automatic checker that matches each evaluated curve to the relevant measurements, computes the agreement with the uncertainties, and reports the points that disagree.

## Why it matters

Data evaluators and library maintainers would use the checker before each release. On day one, a user checks a new evaluation for one nucleus and gets a list of points to review.

## The benchmark

Status: **needed**.

Reference data are the compiled measurements for a set of target nuclei, and the discrepancies reported in a published validation of a library. The benchmark fixes the target set and the matching rules before the freeze. A held-out set of evaluations, chosen by the benchmark keepers after the freeze, is used to check precision, with a human reviewer confirming the flags. The harness reports precision, the number of flags, and the run time on one laptop CPU.

## What exists today

Libraries are checked against measurements by evaluators, using in-house scripts and plots. Some automated comparisons exist, but they are tied to specific libraries and specific measurement compilations. Few tools are open, general, and documented well enough to run on a new library. Many false flags come from mismatched energies or uncertainty conventions, and these are hard to handle without care.

## Where to start

Pick one target nucleus with a rich set of measured neutron cross sections, and match the entries to the evaluated curve. Compute the agreement with the uncertainties, and list the points where the agreement fails. Review the flags by hand, and fix the matching rules that create false flags. Extend to several nuclei, and test on a held-out evaluation. Keep the rules in a readable file so that maintainers can change them.

## What counts

The target is met when at least 90% of flagged points are confirmed by a human check on held-out evaluations, the check fits the time limit, and the known discrepancies are reproduced. Partial credit goes to a checker for one reaction channel on one nucleus, with its flags reviewed.
