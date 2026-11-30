---
id: kaon-epsilon-k-fast-evaluator
title: A fast evaluator for the kaon CP-violation parameter
short: The kaon system shows a small amount of CP violation, and this tool computes the standard measure of it quickly from its inputs.
field: particle
tags:
- kaon
- cp violation
- epsilon k
- flavour physics
- fast evaluation
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Constraints on new particles from kaon mixing could be recomputed for every model point in a scan, not only at one set of inputs.
target:
- metric: Difference from the reference evaluation of the CP-violation parameter ε_K for 10⁴ fresh input sets, in units of the reference uncertainty
  goal: ≤ 0.01
- metric: Wall time for 10⁶ input sets, one 64-core CPU node
  goal: ≤ 30 s
- metric: Agreement of the central value with the published value for the reference inputs, measured as the relative difference
  goal: ≤ 10⁻⁴
compute: A workstation and a set of published input values with their uncertainties. An attempt is a few weeks of work.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In kaon decays, the matter and antimatter versions behave slightly differently. This small effect, called CP violation, is measured with a parameter named epsilon-K. It comes from the Standard Model's quark mixing and is one of the oldest clues about how quarks change type. It is also a sensitive test of new particles that contribute to kaon mixing.

The Standard Model prediction for epsilon-K combines measured quark mixing parameters with hadronic quantities computed on the lattice. Each of these inputs carries an uncertainty, and the prediction depends on how they are combined. The calculation is short, but a model scan repeats it at each point with new inputs.

The task is to build a fast evaluator for epsilon-K and its uncertainty, which matches the reference evaluation for fresh input sets and runs for millions of inputs.

## Why it matters

Flavour theorists use epsilon-K to test models that change kaon mixing. On day one, a group could feed in the inputs of its model and compare the prediction with the measured value.

## The benchmark

Status: **needed**.

The reference is a full evaluation of the Standard Model expression with the published input values and their uncertainties. Fresh input sets are drawn after the evaluator is frozen. The harness compares the central value and the uncertainty with the reference, and checks the published value for the reference inputs.

Timing is measured on one 64-core CPU node for 10⁶ input sets.

## What exists today

The standard expression for epsilon-K is well known, and it is implemented in public flavour packages. Its uncertainty is dominated by the hadronic inputs. A fast evaluator that is checked against the full expression across a large set of inputs is simple to write, but no widely used open tool of this kind is established for scans.

## Where to start

Write the reference evaluation with the published inputs and check its central value against the published result. Then build a fast version that uses the same formula, and compare it on random inputs. Propagate the input uncertainties by sampling, and compare the uncertainty with the reference. Finally, test the speed on a large set of inputs.

## What counts

A solution meets the target if the evaluator agrees with the reference within 0.01 of the reference uncertainty and meets the timing and central value goals. Partial credit is given for an evaluator that meets the agreement goal and reports its uncertainty method, even if the timing goal is not met.
