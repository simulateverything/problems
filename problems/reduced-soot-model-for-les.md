---
id: reduced-soot-model-for-les
title: Soot model cheap enough for large combustion simulations
short: A simple soot model that predicts how much black carbon a flame makes, cheap enough to run inside a full engine simulation.
field: fluids
tags:
- soot
- combustion
- les
- emissions
- reduced-models
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: Engineers could check soot emissions from a new engine or burner in the design simulation, rather than after building hardware.
target:
- metric: Soot volume fraction error vs a sectional soot model on laminar flames, held-out fuels and pressures
  goal: ≤ 25% mean
- metric: Soot volume fraction error vs measured laminar flame data, held-out flames
  goal: ≤ 30% mean
- metric: Extra wall time of the soot model over gas-phase chemistry alone, same LES, one 256-core CPU cluster
  goal: ≤ 25%
compute: Development on a modest cluster. A sectional reference soot run takes hours per flame on a workstation.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Soot forms in fuel-rich pockets of a flame. Tiny particles nucleate, grow and are partly burned away again. Soot is a health and climate concern, and it also radiates heat, which changes the flame. Detailed sectional models track the full particle size distribution and reproduce many laboratory flames well, but they are far too costly to run inside a three-dimensional simulation.

The problem asks for a reduced soot model with only a few transported quantities, which predicts soot levels in new flames and new fuels. It must keep the cost low enough for a full LES and stay close to the detailed model and to measurements on conditions it was not fitted to.

## Why it matters

Emissions and combustion engineers, and designers of aviation and diesel engines. On day one they would compare burner or combustor designs by soot output and check them against emissions limits.

## The benchmark

Status: **needed**.

Reference data come from detailed sectional soot model runs on laminar flames, and from measured soot volume fractions in published laminar flame studies. Held-out part: fuels, pressures and flame conditions not used for fitting, chosen and frozen before testing. The LES cost overhead is measured on a 256-core CPU cluster. The harness reports mean soot volume fraction error against both references and the extra run time.

## What exists today

Sectional and method-of-moments soot models exist in research codes and reproduce many laminar flame measurements reasonably well. They are expensive, and many are tuned to one fuel. Reduced models that run inside large simulations are used in industry, but their errors can reach large factors away from the conditions they were fitted to.

## Where to start

Start with a single laminar ethylene or propane flame that has measured soot data. Implement a two-moment or method-of-moments soot model with simple nucleation, growth and oxidation steps. Fit the few rate constants on one flame, then test on another flame at a different equivalence ratio. Add pressure, and then a second fuel. Compare against a sectional reference in the same flame to see where the moment model breaks down. Keep the cost overhead measurement running throughout.

## What counts

Meeting the held-out accuracy targets and the cost target earns full credit. A model that reproduces laminar flame soot within the first target on one fuel earns partial credit.
