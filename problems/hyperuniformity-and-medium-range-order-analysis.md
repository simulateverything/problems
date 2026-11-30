---
id: hyperuniformity-and-medium-range-order-analysis
title: Analysis of hyperuniformity and medium-range order in disordered solids
short: A tool that measures how evenly the atoms in a disordered solid are spread out at large scales, which is a clue to its hidden order.
field: materials
tags:
- hyperuniformity
- disordered-solids
- structure-analysis
- medium-range-order
- glass
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could check whether a new disordered material has the unusual large-scale order linked to some useful properties, using one agreed measure.
target:
- metric: Structure factor at small wavenumbers for known test configurations, against exact values from their construction
  goal: Error ≤ 1 %
- metric: Hyperuniformity measure of a published model of a disordered packing, against values from an independent analysis code
  goal: Agreement within 5 %
- metric: Time to analyse 10⁶ atoms, one 16-core CPU node
  goal: ≤ 5 minutes
compute: A workstation is enough. The work is Fourier analysis of atomic positions, with no physics solver.
starting_points:
- name: OVITO
  url: https://www.ovito.org
  note: An open tool for atomistic data that can help check positions and visualise the large-scale density fluctuations.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most disordered solids look random at a glance, but some have a hidden order. Their density fluctuations at large scales are unusually small, a property called hyperuniformity. Such structures can give useful optical and transport properties, and they are being studied in glasses, packings and photonic materials.

The measure is simple to state, but its estimate depends on the size of the sample, the way the sample is cut and the range of wavenumbers used. Different papers use different rules, so the same structure can give different answers.

The ask is a tool that takes atomic positions in a box, computes the structure factor and the hyperuniformity measure with stated rules, and checks against exact values on known test configurations. It should report how the answer depends on the sample size.

## Why it matters

Materials researchers who study disordered photonic and packing structures would use it on day one. They would load their simulated or measured structures, check the large-scale order, and compare it with published models.

## The benchmark

Status: **needed**.

Reference data are test configurations with exactly known structure factors, built from known point patterns, and published models of disordered packings analysed with an independent code. The benchmark keepers hold back a held-out set of configurations that is not released. The harness reports the exact-value error, the agreement with the independent code on the held-out set, and the time on one 16-core CPU node.

## What exists today

The structure factor and the hyperuniformity measure are computed in several research codes and scripts, and in general Fourier analysis libraries. Each uses its own rules for box size and wavenumber range. No open tool is known to me that states the rules, is tested against exact configurations, and reports the dependence on sample size.

## Where to start

Build point patterns with known structure factors, such as a lattice and a Poisson pattern, and check the structure factor at small wavenumbers. Write the hyperuniformity measure with a fixed rule for the box and the range. Test the dependence on box size. Then compare with an independent code on one published packing model, and document the rules in the output.

## What counts

Meeting the target needs the exact-value test, the agreement on the published model and the run time together. Partial results are a tool that matches exact structure factors on the test patterns, and a documented rule set that agrees with one independent code.
