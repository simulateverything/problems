---
id: collisional-line-broadening-tables
title: Collisional line broadening for stellar spectra
short: Fast, accurate line widths for atoms bumped by nearby particles, the effect that sets how sharp stellar lines look.
field: astrophysics
tags:
- line-broadening
- stark-effect
- pressure-broadening
- spectroscopy
- atomic-data
difficulty: 48
benchmark: needed
status: open
reviewed: false
unlocks: Spectral models could use line shapes that match quantum calculations for many lines, so that the wings of strong lines, which set abundances, stop depending on rough formulas.
target:
- metric: Half-width and wing shape of hydrogen and metal lines vs quantum-mechanical reference profiles, 4000–8000 K, electron density 10¹⁴–10¹⁷ cm⁻³
  goal: ≤ 5% error in half-width
- metric: Equivalent width of strong lines in synthetic spectra vs the reference profiles, relative error
  goal: ≤ 2%
- metric: Time to compute broadening for 10⁵ lines at one atmospheric layer, one CPU core
  goal: ≤ 1 s
compute: Each layer takes a CPU core for a fraction of a second. Building the tables for a large line list takes a few CPU-days on a cluster.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A spectral line is not infinitely sharp. Nearby charged particles and neutral atoms push on the emitting atom and smear its energy levels, so each line has a width and a shape. The shape depends on temperature and density, and its wings can reach far from the line centre. Standard formulas are fast but are fitted to a limited set of cases, and they can be wrong by large factors for some lines. Quantum calculations are accurate but slow, and they exist for only a fraction of the lines used in abundance work. The task is to build a broadening library that reproduces quantum reference profiles across the range of stellar atmospheres, covers a large line list, and is quick enough to be used in every layer of a model. The wings of strong lines matter most for abundances.

## Why it matters

Abundance analyses of stars depend on how strong lines are measured. Wrong wings make a strong line look too weak or too strong, which shifts the derived abundance. Fixing the broadening improves abundances for every star analysed with that line list.

## The benchmark

Status: **needed**.

The reference is a set of quantum-mechanical broadening profiles for a selection of lines at a grid of temperatures and electron densities, taken from published calculations. Lines and conditions not used to build the library form the held-out test set, selected after the library is frozen. The harness reports half-width and wing errors against the reference, equivalent width errors in synthetic spectra, and the time for 10⁵ lines on one CPU core.

## What exists today

Broadening formulas for hydrogen are well established. For metal lines, many widths are estimated from simple scaling rules, and some are known to be off by factors of a few. Quantum profiles exist for a subset of lines. A library covering a full line list with documented wing accuracy is not available as a standard open product.

## Where to start

Begin with the hydrogen Balmer lines, where reference profiles are well established. Build an interpolation in temperature and electron density, and check the half-width and wing shape at held-out conditions. Then move to a few strong metal lines with published quantum widths. Replace the simple scaling rule only for lines where the reference is measurably better.

## What counts

Meeting the target means matching quantum reference half-widths to within 5% and equivalent widths to within 2%, with 10⁵ lines in one second on one CPU core. Partial credit goes to a library that meets the target for hydrogen lines only, or one that is accurate for the line core but not the wings.
