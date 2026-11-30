---
id: two-loop-master-integral-evaluator
title: Numerical evaluator for two-loop master integrals with sector decomposition
short: A code that evaluates the two-loop Feynman integrals that appear in precision collider calculations, to a stated number of digits.
field: particle
tags:
- feynman-integrals
- loop-amplitudes
- sector-decomposition
- numerical-integration
- perturbative-qcd
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Amplitude calculations with massive particles could be completed numerically at high precision, without waiting for analytic results.
target:
- metric: Relative accuracy of a set of two-loop master integrals with two massive legs, against analytic results or a high-precision reference
  goal: ≤ 10⁻⁶
- metric: Wall time per master integral at the stated precision, one 64-core CPU node
  goal: ≤ 10 s
- metric: 'Stability: fraction of phase-space points where the result is reproduced with a second, independent contour, one 64-core CPU node'
  goal: ≥ 99.9%
compute: Each integral is evaluated at many phase-space points. The cost is in the number of points and the required precision.
starting_points:
- name: FeynCalc
  url: https://github.com/FeynCalc/feyncalc
  note: Mathematica package for Feynman calculus, useful for generating integrands and checks.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Two-loop Feynman integrals are the building blocks of many precision predictions in particle physics. Each one depends on a few kinematic invariants, and it can be written as a multi-dimensional integral over Feynman parameters. The integrand has singular regions, which come from soft and collinear emissions and from thresholds, and these must be handled before the integral can be evaluated.

Sector decomposition splits the integral into pieces where the singularities are explicit, and then numerical integration is applied to each piece. This works, but the cost grows quickly with the number of legs and masses, and the numerical integration can lose precision near thresholds.

The ask is a code that evaluates a standard set of two-loop master integrals with two massive legs, to the stated precision, and that stays stable across phase space.

## Why it matters

Two-loop amplitudes with massive particles, such as top quarks and W and Z bosons, set the theory precision of several cross section predictions. Fast, accurate master integrals make these amplitudes usable in event generators.

## The benchmark

Status: **needed**.

The reference values come from analytic results for a standard set of two-loop masters, where closed forms or high-precision series are known. The held-out part is a set of kinematic points that are chosen after the code is frozen, including points near thresholds. The harness compares the results with the reference, checks stability with an independent contour, and times the evaluation on one 64-core CPU node.

## What exists today

Sector decomposition codes, including the public pySecDec and FIESTA packages, evaluate such integrals numerically. Analytic results exist for many masters, and differential equation methods give high precision for some families. Evaluation is slow for large sets, and the stability near thresholds is still a practical problem for some kinematics.

## Where to start

Reproduce a known two-loop master with a standard sector decomposition, and check the precision against the analytic result. Add a contour deformation to handle thresholds, and test the stability at points near each threshold. Measure the cost per point, and then extend to the full master set.

## What counts

The code meets the target when its masters match the reference to the stated precision with the stated stability and timing. Partial credit goes to correct results for one master at a fixed precision, and to a validated contour deformation near thresholds.
