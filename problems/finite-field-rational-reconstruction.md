---
id: finite-field-rational-reconstruction
title: Rational reconstruction over finite fields for amplitude coefficients
short: A tool that rebuilds exact analytic coefficients of scattering amplitudes from numerical evaluations, modulo large primes.
field: particle
tags:
- finite-fields
- rational-reconstruction
- amplitudes
- symbolic-numeric
- perturbative-qcd
difficulty: 65
benchmark: needed
status: open
reviewed: false
unlocks: Analytic amplitudes for multi-scale processes could be obtained from modest compute, and checked in a way that finite numerical codes cannot match.
target:
- metric: Number of mismatched results out of 1000 random points, against a known reference expression, for a benchmark amplitude with three or more kinematic variables
  goal: ≤ 0 mismatches
- metric: Number of evaluation points needed for a reconstruction, compared with the number of terms in the final expression
  goal: ≤ 2× number of terms
- metric: Wall time for a full reconstruction on one 64-core CPU node
  goal: ≤ 12 h
compute: Many evaluations of the amplitude at finite-field points. Each evaluation is cheap, but the number of points is large.
starting_points:
- name: FeynCalc
  url: https://github.com/FeynCalc/feyncalc
  note: Symbolic package useful for building the test amplitudes and their known expressions.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Scattering amplitudes at high precision are often written as rational functions of kinematic variables and as polynomials in the logarithms of those variables. Getting such expressions analytically is hard, but numerical evaluation is easy. Rational reconstruction bridges the two: amplitudes are evaluated modulo a large prime, at many points, and the rational function is rebuilt from those values.

The method works well when the number of variables and terms is moderate. The number of points grows quickly with the complexity of the expression, and the method needs a good choice of parametrization and of evaluation points. Errors in one evaluation can spoil the whole reconstruction.

The ask is a tool that takes a numerical amplitude over a finite field, reconstructs its rational coefficients exactly, and checks them on held-out points, within a stated time and number of evaluations.

## Why it matters

Exact analytic results are used to check numerical codes and to study the structure of amplitudes. They also make it possible to evaluate predictions fast and at arbitrary precision, which is needed in some precision analyses.

## The benchmark

Status: **needed**.

The reference is a set of benchmark amplitudes with known analytic expressions, such as a published one-loop result with several variables. The held-out part is an amplitude from a later calculation, chosen after the tool is frozen. The harness checks exact agreement on random points not used in the reconstruction, and counts the evaluations and wall time on one 64-core CPU node.

## What exists today

Finite-field reconstruction is used by several groups, with public code for univariate and multivariate reconstruction. It has produced analytic two-loop results for multi-scale processes. Reconstruction of expressions with many variables still needs large numbers of points and careful choices, and few tools run the full pipeline from a numerical amplitude automatically.

## Where to start

Reconstruct a one-loop amplitude with two variables from its finite-field evaluations, and compare with the known expression. Add a third variable and measure how the number of points grows with the number of terms. Use a fixed rule for the parametrization, and check the result at random points that were not used in the fit.

## What counts

The tool meets the target if the reconstructed coefficients match the reference exactly on the held-out amplitude, within the stated evaluation and time limits. Partial credit goes to exact reconstruction of a two-variable amplitude, and to a documented rule for the number of points.
