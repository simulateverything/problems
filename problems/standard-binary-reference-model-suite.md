---
id: standard-binary-reference-model-suite
title: Standard test suite for binary evolution codes
short: A shared set of reference binary models that any evolution code can run, so that differences between codes can be traced and checked.
field: astrophysics
tags:
- binary evolution
- benchmark
- reproducibility
- stellar codes
- test suite
difficulty: 18
benchmark: needed
status: open
reviewed: false
unlocks: Groups could check a new binary code against the field's agreed reference cases in an afternoon, and differences between codes would become easy to explain.
target:
- metric: Agreement of final masses and orbital separation with the published reference results for a set of standard binaries, relative difference
  goal: ≤ 1 %
- metric: Time to run the full suite, one 16-core CPU node
  goal: ≤ 2 hours
- metric: Licence of the suite
  goal: OSI-approved licence, builds from source
compute: Running the full suite needs one CPU node for a few hours. The main cost is writing the test definitions.
starting_points:
- name: MESA
  url: https://docs.mesastar.org
  note: A public stellar evolution code with binary capability, a natural first target for the suite.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Binary evolution codes are used across the field, but they make different choices for the same physics. Two codes can give different final masses for the same pair of stars, and the reason is often hard to find. Published results rarely report enough detail for another group to reproduce them.

A shared set of reference cases would let each code be checked against the same answers. The cases must cover mass transfer, tides and common envelope, and each case must be defined well enough that it can be run without guesswork.

The problem asks for a standard suite of binary reference models, with defined inputs and published reference outputs. It should run automatically, report differences clearly, and explain which choices cause each difference.

## Why it matters

Stellar modellers can use the suite to check codes before publishing results. Population modellers can use it to see how a code's choices change the outputs they depend on.

## The benchmark

Status: **needed**.

Reference outputs come from published binary evolution results whose inputs are fully stated. The benchmark keepers keep a held-out set of cases, not in the public suite, that test a code's behaviour on unusual inputs. The harness reports the agreement on the public cases, the agreement on the held-out cases, and the suite run time on the stated CPU node.

## What exists today

Some codes publish test cases in their documentation, and a few groups have compared codes on shared cases. There is no widely used, fully defined suite that covers mass transfer, tides and common envelope together, and comparison studies have usually been one-off efforts.

## Where to start

Collect a small set of binary cases from published comparison studies and state every input in a machine-readable form. Run them with two public codes and record where the outputs differ. Define a clear tolerance for each output and document the known causes of difference. Add held-back cases that the public set does not reveal. Publish the suite with a script that reports results.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a suite that reproduces the published results for one stage of evolution, and to a written list of the choices behind each difference.
