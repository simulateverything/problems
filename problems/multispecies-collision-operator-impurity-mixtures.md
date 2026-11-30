---
id: multispecies-collision-operator-impurity-mixtures
title: Collision operator for multi-species plasma mixtures with impurities
short: A collision rule for a fusion plasma that mixes fuel ions, electrons and heavier impurities, each with its own speed distribution.
field: plasma
tags:
- collision operator
- multispecies
- impurities
- mixtures
- kinetic
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Impurity mixing and heating in kinetic codes could be computed with the correct collision coupling, not with a single-ion approximation.
target:
- metric: Relaxation rates of each species' distribution vs a converged reference operator on the benchmark mixtures, relative error
  goal: ≤ 3 %
- metric: Conservation of total particle number, momentum and energy across all species, relative error
  goal: ≤ 10⁻⁷
- metric: Wall time for one operator evaluation with three species on the benchmark grid, one H100 GPU
  goal: ≤ 20 ms
compute: One GPU for development and timing. Reference results come from a converged CPU implementation for the same mixtures.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A real fusion plasma contains more than one ion species. Fuel ions, electrons and heavier impurities each collide with each other, and the collisions exchange momentum and energy between them. A kinetic code that handles only one ion species gets this coupling wrong, and the impurity content is one of the main things that sets the core performance.

The multispecies operator must couple all pairs of species, keeping the conservation laws exact across the mixture. The cost grows with the number of species, and the mass and charge differences make some integrals hard to converge on a grid.

The problem asks for a multispecies collision operator that gives the relaxation rates of each species within the target, conserves the totals, and runs fast on a GPU for a three-species mixture.

## Why it matters

Kinetic code developers need the mixture coupling for impurity and fuel studies. On day one, a group could check the impurity heating and momentum exchange in a mixed plasma against the operator, rather than assuming them.

## The benchmark

Status: **needed**.

The reference is a converged multispecies operator on benchmark mixtures, with relaxation rates and conservation checks. A second mixture with different species and temperatures is generated after the operator is frozen and held out. The harness compares rates and conservation on that mixture, and times one evaluation on one H100.

## What exists today

Multispecies operators exist in some kinetic and transport codes, usually in simplified form. Full operators with all species pairs are used in a few research codes. GPU implementations for mixtures are not standard, and checks on heavy impurities at high charge state are limited.

## Where to start

Start with a two-species case, electrons and one ion species, and reproduce the reference rates. Add the impurity species and check the cross-species terms. Verify the conservation sums after each addition. Profile the species-pair loop, which dominates the cost. Report the impurity charge and mass ratios where the rates are hardest to converge.

## What counts

An operator that meets the rate, conservation and timing targets on the held-out mixture meets the problem. Partial credit goes to a correct two-species operator, or one that conserves totals but misses the impurity rates.
