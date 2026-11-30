---
id: neoclassical-code-cross-benchmark
title: Shared benchmark set for stellarator neoclassical codes
short: A common set of stellarator configurations and reference answers that lets different transport codes be compared on equal terms.
field: plasma
tags:
- benchmark
- neoclassical transport
- stellarator
- validation
- open data
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: Code developers and design teams could tell which transport codes to trust for which shapes, instead of guessing from papers.
target:
- metric: Spread between codes on the shared configuration set, relative range of the transport coefficients
  goal: ≤ 5%
- metric: Number of independent codes that run the full set from the shared spec, pass/fail
  goal: At least three codes
- metric: Time to run the full set, one 16-core CPU node
  goal: ≤ 1 day
compute: Running the full set on a CPU node takes about a day per code. The main cost is the human work of writing a clear specification and checking results.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Stellarator designers depend on neoclassical transport codes, but there are several, and they do not always agree. A shape that looks good in one code can look poor in another. When that happens, nobody can say which code is right, because there is no shared set of test cases with agreed answers.

The missing piece is a benchmark: a fixed set of configurations, a precise specification of the physics and numerical settings, and reference answers from several codes run carefully. Without that, every code is judged by its authors.

This problem asks for that shared benchmark set. It must be specific enough that independent codes can be run from it, and broad enough to cover the shapes designers actually use.

## Why it matters

Code developers and stellarator design teams would use the benchmark to test new codes and to choose which code to trust for a given shape class. On day one, a team would run its own candidate shapes through the three best-agreeing codes and flag any shape where they disagree.

## The benchmark

Status: **needed**.

The benchmark is itself the reference: a set of published stellarator configurations with clear input files, plus agreed answers from at least three independent codes. A further set of configurations is generated with a fixed seed after the spec is frozen, and new codes are judged on it without seeing the answers.

The harness reports the spread between codes and whether each code reproduces the agreed values within the stated tolerance.

## What exists today

Some stellarator neoclassical codes have been compared against each other in individual papers, but there is no standing benchmark that every code is expected to run. Comparisons are usually for a handful of shapes and a single set of settings. Honest status: the codes are mature, but the agreement between them has not been tested systematically on a common public set.

## Where to start

Collect the input files and settings that already appear in published comparisons, and check that each one runs from the file alone. Write a specification that fixes every numerical setting, including grid sizes and tolerances. Run each code on the full set, record the spread, and investigate every case where codes disagree by more than the tolerance. Publish the inputs and outputs in a stable format.

## What counts

A benchmark set with an agreed reference, a spec that three independent codes can run from, and a spread within the target meets the goal. Partial credit goes to a spec that runs on two codes, or to a set that covers a single shape family.
