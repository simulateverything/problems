---
id: mellin-barnes-integral-evaluator
title: Mellin-Barnes evaluator for one-loop and two-loop integrals with contour control
short: A code that evaluates Mellin-Barnes representations of Feynman integrals, with contours chosen automatically so the numbers are reliable.
field: particle
tags:
- mellin-barnes
- feynman-integrals
- numerical-integration
- contour-deformation
- loop-amplitudes
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: Integrals that are awkward for other methods could be evaluated routinely, which speeds up checks of new amplitude codes.
target:
- metric: Agreement with analytic results for a set of one-loop and two-loop Mellin-Barnes integrals, relative difference
  goal: ≤ 10⁻⁸
- metric: Fraction of integrals where the automatic contour fails and needs manual input, on a test set of 200 integrals
  goal: ≤ 1%
- metric: Time to evaluate one integral to 8 digits, one laptop CPU
  goal: ≤ 10 s
compute: Evaluation is cheap for one integral. Test runs over many integrals take a few CPU hours.
starting_points:
- name: FeynCalc
  url: https://github.com/FeynCalc/feyncalc
  note: Package for symbolic Feynman calculus, useful for setting up the integrals to test.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A Mellin-Barnes representation writes a Feynman integral as a contour integral over a complex variable. Closing the contour picks up residues and gives series expansions, which are useful for limits and for checking other results. Numerical evaluation of the contour integral is also possible, but the contour must avoid poles, and a bad choice gives results that look plausible and are wrong.

Automatic contour choice is possible for many cases, but it requires testing each integral, and the choice can fail when several poles are close together. Codes that handle these integrals are used by specialists, and their output is hard to check without an analytic result.

The ask is an evaluator that chooses the contour automatically, verifies the result, and matches analytic results on a test set of one-loop and two-loop integrals to the stated precision.

## Why it matters

Mellin-Barnes integrals arise in many amplitude calculations and in checks of other methods. A reliable evaluator makes these checks routine and helps catch errors in larger calculations.

## The benchmark

Status: **needed**.

The reference is a set of one-loop and two-loop integrals with known analytic results from the literature. The held-out part is a second set of integrals generated after the evaluator is frozen, with parameters chosen to include close poles. The harness compares results with the analytic values, counts the cases where manual input is needed, and times evaluation on a laptop CPU.

## What exists today

Public Mellin-Barnes tools, such as MB.m and related packages, can evaluate many integrals analytically and numerically, and they are used widely. Automatic numerical evaluation with contour control exists in some tools, but failure cases still need expert input, and the reliability of automatic choices is not benchmarked on a large common set.

## Where to start

Evaluate a known one-loop integral with a simple Mellin-Barnes form, and compare with its analytic result. Add an automatic contour rule that checks the pole positions. Test on a growing set of two-loop integrals, and record the failure cases. Refine the rule for close poles, and freeze it before testing on the held-out set.

## What counts

The evaluator meets the target when its results match the analytic values on the held-out set, with the failure rate and timing met. Partial credit goes to correct results for one-loop integrals, and to a documented list of failure cases with a rule that catches most of them.
