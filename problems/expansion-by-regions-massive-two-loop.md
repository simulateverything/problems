---
id: expansion-by-regions-massive-two-loop
title: Expansion-by-regions evaluator for massive two-loop integrals
short: A code that expands two-loop integrals with a small mass or momentum scale into simpler pieces, giving fast, accurate approximations in hard kinematic limits.
field: particle
tags:
- expansion-by-regions
- feynman-integrals
- asymptotic-expansion
- massive-particles
- loop-amplitudes
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Amplitudes in high-energy limits, where some masses are small, could be written as fast series, which gives quick predictions for many kinematic points.
target:
- metric: Agreement of the expanded integrals with exact numerical values at 500 points in the expansion region, relative difference at the leading power
  goal: ≤ 10⁻⁶
- metric: Number of terms needed for 6-digit agreement at the stated expansion parameter, compared with the leading-power result
  goal: ≤ 10 terms
- metric: Time to evaluate the expansion at one point, one 64-core CPU node, single thread
  goal: ≤ 1 ms
compute: Generating the regions is symbolic and cheap. Checks against exact values need a numerical integration on each point.
starting_points:
- name: FeynCalc
  url: https://github.com/FeynCalc/feyncalc
  note: Symbolic package for setting up the integrals and the region expansions.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many two-loop integrals depend on several scales, such as a heavy mass and a light mass or a large and a small momentum. When one scale is much smaller than the others, the integral can be expanded in the ratio of scales. Expansion by regions splits the integration into parts where each momentum is hard, soft, collinear or ultra-soft, and each part becomes a simpler integral.

The method is systematic, but the number of regions grows with the number of scales, and some regions are hard to identify. The series also converges only in a restricted range, so the choice of expansion parameter matters for the final accuracy.

The ask is an evaluator that generates the regions automatically, sums their contributions to a stated number of terms, and matches exact numerical values in the expansion region, within the stated precision and speed.

## Why it matters

Expansions of this kind are used to get analytic results in high-energy limits, which show up in Higgs and top quark calculations. A fast and reliable expansion lets groups check and extend the numerical codes they use for these processes.

## The benchmark

Status: **needed**.

The reference is exact numerical values for a set of two-loop integrals with two or more scales, computed with a high-precision numerical method. The held-out part is a set of integrals and expansion regions chosen after the evaluator is frozen, with the expansion parameter spanning the range where the series is valid. The harness compares expanded and exact values at 500 points and times the evaluation on one core.

## What exists today

Expansion by regions is an established method, and several public tools generate the regions and evaluate the resulting integrals for standard cases. Automation is strongest for one or two scales, and the convergence and the choice of regions still require expert judgment for complex integrals. Many published expansions were built by hand.

## Where to start

Expand a known one-loop integral with two scales by regions, and check the series against the exact result. Extend to a two-loop integral with a single small mass. Generate the regions with a stated algorithm, and check that the leading term is correct at several points. Then add the next-to-leading terms and test the held-out points.

## What counts

The evaluator meets the target if the expansions match the exact values at the stated precision and term count on the held-out integrals, and if the evaluation time is met. Partial credit goes to a correct leading-power expansion of a one-loop integral, and to a two-loop integral with a region list that matches a published result.
