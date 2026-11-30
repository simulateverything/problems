---
id: heavy-ion-stopping-power-tables
title: Stopping power tables for heavy ions in compound materials
short: A table of how fast heavy charged particles lose energy in materials, used to predict ranges and deposited dose in detectors and therapy.
field: nuclear
tags:
- stopping-power
- heavy-ions
- range
- dosimetry
- tables
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Ion beam and detector teams could get stopping powers for compound and new materials from one consistent method, rather than from a mix of fits.
target:
- metric: Stopping power vs measured values for 30 benchmark ion and material combinations, mean relative error
  goal: ≤ 3 %
- metric: Projected range vs measured ranges for the same combinations, mean relative error
  goal: ≤ 5 %
- metric: Time to build a table for 100 ions and 200 materials, one 8-core laptop CPU
  goal: ≤ 1 h
- metric: 'Licence: OSI-approved, builds from source'
  goal: pass
compute: Stopping calculations for each ion and material over a grid of energies, from standard formulas with shell corrections. Light compute on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A heavy ion loses energy as it passes through matter, and the rate of loss depends on its charge, its speed and the material. Stopping power tables give this rate, and they set the range of the ion and where it deposits dose. They matter for ion beam therapy, space radiation and detector design. Standard formulas work well for simple materials, but compound materials and very slow or very fast ions are less certain. The ask is an open table builder that gives stopping powers and ranges for many ions and materials, checked against measured values held back for testing.

## Why it matters

Ion therapy and detector groups use the ranges to plan beams and to predict signals. On day one, a planner builds a table for a new compound and checks the range of an ion beam against a measured depth profile.

## The benchmark

Status: **needed**.

Reference values are measured stopping powers and projected ranges for heavy ions in a range of materials, from public experimental compilations. Thirty combinations form a blind, held-out set kept by benchmark keepers, and the author does not see those measurements. The harness compares stopping powers and ranges on that set, and times the table build on one 8-core laptop CPU.

## What exists today

Standard stopping power formulas and tables are widely used in therapy and detector work. They are accurate for elements and simple compounds, and less so for compounds and ions far from the measured range. Few open tables give a documented accuracy for each ion-material pair.

## Where to start

Compute the stopping power of a single ion in one element over a range of energies, and compare with the measured values. Add a compound with Bragg additivity, and check the error. Then extend to more ions and materials, and to the blind set.

## What counts

Meeting the target means passing all four lines on the blind combinations. Partial credit goes to a table that matches the measured stopping powers within 5 % for elements and simple compounds.
