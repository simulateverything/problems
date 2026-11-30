---
id: plasma-screening-factor-tool
title: Plasma screening factors for charged-particle reactions in stars
short: A tool that gives the boost to nuclear reaction rates when charged particles in dense stellar plasma shield each other.
field: nuclear
tags:
- plasma-screening
- reaction-rates
- stellar
- dense-plasma
- nucleosynthesis
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Stellar and network modellers could apply consistent screening corrections across a full rate library, rather than one ad hoc formula per reaction.
target:
- metric: Screening enhancement factor vs a reference plasma calculation on 500 fresh density and temperature points, maximum error in log10
  goal: ≤ 0.05 dex
- metric: 'Strong screening limit: agreement with the reference at the highest coupling values, mean error in log10'
  goal: ≤ 0.1 dex
- metric: Evaluation time for 10⁶ density and temperature points, one 8-core laptop CPU
  goal: ≤ 10 s
- metric: 'Licence: OSI-approved, builds from source'
  goal: pass
compute: Cheap per point, with a few formulas evaluated over a grid. Most time goes into the table generation.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In a dense plasma, the charged particles that would normally repel each other are partly shielded by the surrounding electrons and ions. Two nuclei then meet more often, and nuclear reactions run faster. This effect, called plasma screening, can change the rate of a charged-particle reaction by a large factor in white dwarfs, neutron star crusts and some stellar explosions. Several formulas exist, and they differ most in the strongly coupled regime. The ask is an open tool that gives screening factors across the full range of density and temperature, matches a reference plasma calculation, and is simple enough to link to any network code.

## Why it matters

Nuclear network codes for explosions and dense stellar layers apply screening to every charged-particle reaction. On day one, a modeller adds the screening factors to a network and checks the reaction rates in the dense layers.

## The benchmark

Status: **needed**.

Reference values come from published plasma calculations for screening factors over a range of densities, temperatures and charges. Five hundred density and temperature points form a blind set held back by benchmark keepers, with reference values the author never sees. The harness compares enhancement factors at those points and times a grid of 10⁶ points on an 8-core laptop CPU.

## What exists today

Several analytic screening formulas are in common use, and they are accurate in the weak screening regime. They differ in the strongly coupled regime that applies in white dwarfs and neutron star crusts. A single open tool with a documented error in each regime is not yet common.

## Where to start

Implement the weak screening formula and the standard strong screening formula, and compare them on the reference points. Find the regime boundary where the two disagree most. Add an interpolated treatment across that boundary, and fit its parameters to the reference data. Publish the regime-by-regime error table with the code.

## What counts

Meeting the target means passing all four lines on the blind points. Partial credit goes to a tool that meets the weak and strong limits, even if the interpolation across the boundary misses the first line.
