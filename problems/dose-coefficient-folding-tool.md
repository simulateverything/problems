---
id: dose-coefficient-folding-tool
title: A tool that folds radiation fluence spectra into dose rates
short: A small, checked tool that turns particle fluence spectra from a transport run into dose rates, using standard dose conversion factors.
field: nuclear
tags:
- dosimetry
- fluence
- dose
- radiation-protection
- conversion
difficulty: 20
benchmark: needed
status: open
reviewed: false
unlocks: Every transport result could be turned into a dose quantity with one checked step, so that dose comparisons between teams use the same conversion.
target:
- metric: Dose equivalent for 20 standard reference fluence spectra vs the reference folding, mean relative error
  goal: ≤ 0.5 %
- metric: 'Energy grid handling: dose error when the input spectrum is resampled to a coarser grid, same 20 spectra'
  goal: ≤ 1 %
- metric: Wall time for 10⁴ fluence spectra, one 8-core laptop CPU
  goal: ≤ 5 s
- metric: 'Licence: OSI-approved, builds from source'
  goal: pass
compute: A sum over energy bins for each spectrum, multiplied by conversion coefficients. Seconds on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Transport codes report particle fluence, which counts particles per unit area at each energy. Radiation protection rules set limits on dose, which depends on the type and energy of the particle. The link between them is a set of published conversion coefficients, which differ for each particle type and each dose quantity. Teams often apply these by hand, with different interpolation rules and different energy grids. The ask is an open tool that takes a fluence spectrum, applies the standard coefficients with a clear interpolation rule, and reports the dose and the error from resampling. It must agree with a reference folding on fresh spectra.

## Why it matters

Radiation protection teams compare transport results against dose limits. On day one, a team folds its fluence spectra with the tool and reports the dose equivalent behind a shield.

## The benchmark

Status: **needed**.

Reference values come from standard folding calculations of reference fluence spectra, using published conversion coefficients. Twenty fresh spectra form a blind set kept by benchmark keepers, and the author does not see their reference doses. The harness compares dose equivalents on that set, tests resampling error, and times 10⁴ spectra on one 8-core laptop CPU.

## What exists today

Standard conversion coefficients are published by radiation protection bodies, and most transport codes include a folding step. Interpolation and grid choices differ between codes. Few open tools document these choices and report the error they introduce.

## Where to start

Take one particle type and one dose quantity. Fold a simple spectrum by hand and compare with the reference. Add interpolation in energy, and then the other particle types. Test the resampling error on the reference spectra.

## What counts

Meeting the target means passing all four lines on the blind spectra. Partial credit goes to a tool that matches the reference dose for one particle type to within 0.5 %.
