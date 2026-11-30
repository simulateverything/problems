---
id: ibp-reduction-three-loop-families
title: Integration-by-parts reduction for three-loop integral families
short: A reduction code that expresses large sets of three-loop Feynman integrals in terms of a small set of master integrals.
field: particle
tags:
- integration-by-parts
- feynman-integrals
- reduction
- three-loop
- finite-fields
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Three-loop calculations for collider processes could be set up without the reduction step becoming the bottleneck.
target:
- metric: Reduction of a standard three-loop family with five or more scales to master integrals, time on one 64-core CPU node
  goal: ≤ 24 h
- metric: Number of mismatched results out of 1000 random points, against an established reduction code
  goal: ≤ 0 mismatches
- metric: Number of master integrals found, compared with a published reference count for the same family
  goal: equal to reference
compute: The reduction runs on a large CPU node for many hours. Memory is the main limit.
starting_points:
- name: FeynCalc
  url: https://github.com/FeynCalc/feyncalc
  note: Package for Feynman integrand manipulation, useful for generating the integral families.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Three-loop Feynman integrals appear in the precision predictions for processes such as Higgs and multi-jet production. A single process contains thousands of integrals, and integration-by-parts identities relate them to each other. Solving these linear relations reduces all integrals in a family to a small set of master integrals, which then have to be evaluated separately.

The reduction is limited by the size of the linear systems. Linear algebra over finite fields, with rational reconstruction afterwards, is the main method, but the systems grow quickly with the number of scales and the number of loops, and memory becomes the bottleneck.

The ask is a reduction code for a standard three-loop family with five or more scales, which finishes in a day on a large CPU node, gives results that match an established code exactly, and finds the published number of master integrals.

## Why it matters

Three-loop reductions set the precision of the most demanding theory predictions at colliders. A faster and more reliable reduction lets groups add new processes and masses without redoing the whole linear algebra.

## The benchmark

Status: **needed**.

The reference is an established reduction code and a published list of master integrals for a standard three-loop family with several scales. The held-out part is a set of kinematic points and a family not used in the validation, chosen after the code is frozen. The harness compares the master integral count, checks the reduced results at random rational points, and times the reduction on one 64-core CPU node with a stated memory limit.

## What exists today

Public reduction codes, such as Kira and FIRE-type programs, handle many two-loop and some three-loop families, with finite-field methods reducing memory use. Large three-loop families with many scales remain slow, and results depend on the choice of seeds and ordering. Publications report reductions that take days on large clusters.

## Where to start

Reproduce the reduction of a known two-loop family with a public code, and check the master integral count. Extend to a simpler three-loop family with four scales, and compare with a published result. Measure the time and memory as the number of scales grows. Use finite-field reconstruction, and check the agreement with the reference at random points.

## What counts

The code meets the target when it reduces the stated family within the time and memory limits, gives exact agreement with the reference and finds the published number of masters. Partial credit goes to a correct reduction of a two-loop family with five scales, and to a three-loop family with a stated number of scales.
