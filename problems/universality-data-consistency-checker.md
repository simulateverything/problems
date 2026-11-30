---
id: universality-data-consistency-checker
title: A checker that tests critical exponents against universal relations
short: A tool that checks reported critical exponents for universality classes against the exact relations they must satisfy.
field: quantum-matter
tags:
- critical exponents
- scaling relations
- universality
- data checking
- statistics
difficulty: 12
benchmark: needed
status: open
reviewed: false
unlocks: Papers and databases could flag exponent sets that break known scaling relations, before they are cited.
target:
- metric: Violated scaling relations flagged in a set of 50 synthetic exponent sets with known errors, recall
  goal: ≥ 95 %
- metric: Agreement with the textbook scaling relations on 5 standard universality classes, absolute difference
  goal: ≤ 10⁻⁶
- metric: Run time for a batch of 200 exponent sets, one 8-core laptop CPU
  goal: ≤ 1 min
compute: Arithmetic on exponents with propagated uncertainties. A laptop is enough.
starting_points:
- name: SciPy
  url: https://scipy.org
  note: Standard open Python tools for simple numerical work and uncertainty propagation.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Critical exponents are linked by exact relations that come from scaling and from the way thermodynamic quantities combine. In a given universality class, a reported set of exponents must satisfy these relations within its errors. Papers and tables do not always check this, and a mismatch can point to a fitting error or a wrong class.

The task is a checker that takes a set of reported exponents, with errors, and tests it against the standard scaling relations for the stated class. It should say which relations hold, which fail, and by how much, and should admit when the errors are too large to decide.

The checker is a simple tool, but its value comes from being consistent and from reporting uncertainty honestly.

## Why it matters

Those who compile exponent tables, and those who review them, can use the checker to catch inconsistent sets before they spread. It helps students learn how the relations link the exponents.

## The benchmark

Status: **needed**.

Reference data come from the textbook scaling relations for five standard universality classes, and from synthetic sets with known errors, some of which break a relation. The benchmark uses sets fixed after the tool is frozen, and a second batch held back for the final check. The harness reports the recall of violations on synthetic sets, the agreement with the textbook relations, and the batch run time.

## What exists today

Scaling relations are standard textbook material, and many authors check them by hand. Few tools automate the check with uncertainties, and none is widely used as a common standard.

## Where to start

- Write the textbook relations for a standard class, and check them on exact values.
- Add uncertainty propagation, and test on synthetic sets with known errors.
- Build the flags so that the output says when the errors are too large to decide.
- Test on a batch of published exponent sets and report the results.

## What counts

Meeting the recall target and the textbook agreement target earns full credit. A checker that handles the textbook relations correctly, without uncertainties, earns partial credit.
