---
id: conformal-bootstrap-open-solver
title: An open conformal bootstrap solver for quantum critical exponents
short: An open solver that narrows the critical exponents of a quantum phase transition using only the rules a critical point must obey.
field: quantum-matter
tags:
- conformal bootstrap
- critical exponents
- semidefinite programming
- criticality
- universality
difficulty: 80
benchmark: needed
status: open
reviewed: false
unlocks: Critical exponents could be bounded from first principles for many universality classes, giving an independent check on numerical and experimental values.
target:
- metric: Allowed range of the leading scaling dimension for the 3D Ising universality class, width of bound vs the best published bound
  goal: ≤ the best published width at the same truncation
- metric: 'Pass/fail: O(2) bounds consistent with a published reference set (no bound excludes a published value)'
  goal: Pass
- metric: Wall time for one bootstrap bound at truncation order 20, one 64-core CPU node
  goal: ≤ 12 h
compute: Large semidefinite programs with many thousand-by-thousand matrices, with arithmetic in high precision. A large CPU node is needed for the high-order runs.
starting_points:
- name: SDPB
  url: https://github.com/davidsd/sdpb
  note: An open high-precision semidefinite solver built for conformal bootstrap problems.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A critical point is a special state of matter, such as the moment a magnet loses its order. The numbers that describe how it behaves, the critical exponents, are hard to compute directly. The conformal bootstrap takes a different route. It uses the symmetry of the critical point to write rules that the numbers must satisfy, and then searches for the region they can occupy.

The search is a large optimisation problem, solved with semidefinite programming. The solvers are accurate but need high-precision arithmetic, and the sizes grow fast with the order of the truncation. Only a few groups have run the most demanding cases.

The task is an open, tested solver that takes a symmetry class and returns bounds on its low-lying scaling dimensions. It should reproduce known bounds for standard classes, and should be checked against published tables before it is used on new ones.

## Why it matters

Theorists who study critical points use bootstrap bounds as an independent check on Monte Carlo and experimental exponents. An open solver would let more groups run the cases and reproduce the bounds, instead of depending on a few codes.

## The benchmark

Status: **needed**.

Reference data come from published bootstrap bounds for standard universality classes, which the benchmark reproduces at the same truncation. The benchmark uses symmetry classes and truncation orders fixed after the solver is frozen, and a second set of cases held back for the final check. The harness reports the width of the bounds against the published width, the agreement with the reference tables, and the run time on one reference node.

## What exists today

A few high-precision bootstrap codes exist and have produced some of the sharpest bounds known for standard classes. They are demanding to install and run, and their results are hard to reproduce without expert setup. Bounds for more complicated symmetry classes are much less developed.

## Where to start

- Reproduce a published low-order bound for a standard class, using the open solver.
- Check the numerical precision by changing the arithmetic digits and the truncation.
- Automate the setup of the semidefinite problem from the symmetry class.
- Extend to a new class, and compare with any published bounds for it.

## What counts

Matching published bounds within the target on held-out classes earns full credit. A solver that reproduces the published bounds at low truncation earns partial credit.
