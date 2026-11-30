---
id: stellar-neutrino-loss-rates-tables
title: Neutrino energy loss rates for stellar interiors
short: Fast, accurate values for how much energy hot stellar plasma loses to escaping neutrinos.
field: astrophysics
tags:
- neutrino-losses
- stellar-cooling
- plasma-physics
- rate-tables
- stellar-evolution
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Stellar models could include neutrino cooling in every zone without a slow inner integration, improving predictions for late-stage evolution and white dwarf cooling.
target:
- metric: Total neutrino emission rate vs published reference rates over a density–temperature grid
  goal: ≤ 1% error
- metric: Time for 10⁶ rate evaluations, one CPU core
  goal: ≤ 1 s
- metric: Sensitivity of emission to the plasma composition, vs a full reference calculation of the same mixtures
  goal: ≤ 2% error
compute: A CPU core can evaluate the rates for one zone in microseconds. Building the table takes a few CPU-hours on a laptop.
starting_points:
- name: MESA documentation
  url: https://docs.mesastar.org
  note: A stellar code that includes neutrino loss rates, used as a practical comparison.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In hot, dense stars, neutrinos can escape directly from the plasma and carry energy away. This cooling matters in late stages of stellar life, in white dwarfs, and in the cores of massive stars before collapse. Several processes contribute, including pair creation, photon decay into neutrinos, plasmon decay, and bremsstrahlung from electrons scattering off ions. Each has a known rate formula valid in its own regime. Stellar models need the sum of these rates in every zone, at many densities and temperatures, and the sum must join smoothly across regime boundaries. The task is to build an open rate library that covers the full range, matches a trusted reference, and is fast enough to run inside a stellar evolution step.

## Why it matters

Stellar evolution modellers need neutrino cooling to set the timing of helium burning and the cooling curves of white dwarfs. Researchers who date stellar clusters rely on these timings, so an error in the cooling rate changes the age they report.

## The benchmark

Status: **needed**.

The reference is a set of published, widely used emission rates evaluated on a dense density–temperature grid, including the regime boundaries. Test points are drawn after the library is frozen, and some use plasma compositions not in the calibration. The harness reports rate errors against the reference, the evaluation time for a million points on one CPU core, and the composition sensitivity against a full calculation.

## What exists today

Standard neutrino emission rates for stellar plasma are published and used in most stellar codes, and they agree with each other to a few percent in most of the range. Their combined use across regime boundaries is sometimes approximate. Efficient open tables are available in some codes, but a single library with documented accuracy over the full range has not been widely tested.

## Where to start

Begin with the pair and photo processes, which dominate at high temperature, and check each against its published formula. Add plasmon decay and bremsstrahlung, then blend the regimes with a smooth weight. Build a grid in logarithmic density and temperature and interpolate in log space. Test the total rate at several points where the regimes meet.

## What counts

Meeting the target means matching the reference total rate to within 1% and composition sensitivity to within 2%, with a million evaluations in one second on a CPU core. Partial credit goes to a library that meets the target over the photo and pair regimes only, or one that is accurate but takes more than a second for the million points.
