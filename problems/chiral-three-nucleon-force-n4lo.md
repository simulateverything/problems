---
id: chiral-three-nucleon-force-n4lo
title: Next-to-next-to-next-to-leading order three-nucleon force
short: A complete, open implementation of the highest-order chiral three-nucleon force, with error estimates for each term.
field: nuclear
tags:
- three-nucleon-force
- chiral-eft
- n4lo
- nuclear-forces
- error-estimate
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Ab initio calculations of heavier nuclei could use a three-nucleon force at the next order, with an error estimate that comes from the expansion itself.
target:
- metric: Three-nucleon contact and long-range terms vs. an independent reference implementation at each order, fixed configurations
  goal: ≤ 10⁻⁶ relative
- metric: Triton and helium-4 binding energies vs. measured values, same fitted interaction
  goal: ≤ 0.5 MeV
- metric: 'Test: the force at each order is generated from its published definition, with a documented list of terms'
  goal: Pass
compute: Evaluation of many three-body configurations on a CPU node, plus few-body runs to check the fit. Needs a reference implementation and the published expressions.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Three-nucleon forces are needed to describe nuclei correctly, and they are the largest source of difficulty in ab initio calculations. Chiral effective field theory gives them in an ordered series, and the highest orders are the most complicated. Several of these terms have been derived, and some have been implemented in research codes, but a complete open version with checks is not available. The problem asks for an open implementation of the full order, with each term checked against an independent reference and an error estimate for the truncation. The implementation should work in standard few-body and many-body codes.

## Why it matters

Nuclear theorists who build ab initio models of heavier nuclei would use the force to test the size of three-nucleon effects. On day one, a user loads the force at the chosen order and computes the binding energy of a few-nucleon system.

## The benchmark

Status: **needed**.

Reference values come from independent implementations of the same terms on fixed three-nucleon configurations, and from measured binding energies of the triton and helium-4. The benchmark fixes the configurations and the fitted constants before the freeze. A held-out set of configurations, chosen by the benchmark keepers after the freeze, is used for the final check. The harness reports relative errors per term, the binding energies, and the run time on one 64-core CPU node.

## What exists today

The highest-order three-nucleon terms have been derived in the literature and used in several research calculations. Their implementations are not always public, and some groups use only part of the force. Checks of individual terms against independent codes exist but are scattered. The result is that the full force at the highest order is hard to reproduce from open sources.

## Where to start

Begin with the leading three-nucleon term, and implement it for a few configurations. Compare with an independent implementation, and fix any mismatch. Add the next orders one at a time, and check each against the published expressions. Fit the constants to the few-body binding energies, and compare the truncation spread between orders. Document each term and the source for it, and make the code run in a standard few-body solver.

## What counts

The target is met when each term agrees with the reference to 10⁻⁶ on the fixed configurations, the few-body binding energies are within 0.5 MeV, and the documentation is complete. Partial credit goes to a correct implementation up to the leading orders, with checked terms listed.
