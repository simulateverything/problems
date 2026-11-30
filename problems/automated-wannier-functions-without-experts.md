---
id: automated-wannier-functions-without-experts
title: Automatic Wannier function construction for band structures
short: A tool that builds a compact, accurate model of the electron bands in a crystal from a standard calculation, without an expert choosing the settings.
field: materials
tags:
- wannier-functions
- band-structure
- electronic-structure
- automation
- crystals
difficulty: 27
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could get a fast band model for transport calculations for any crystal in their list, with no hand-tuned starting points.
target:
- metric: Band energies across the Brillouin zone against the full calculation, for 30 held-out crystals, in the energy window of interest
  goal: Maximum error ≤ 20 meV
- metric: Fraction of crystals that converge without manual input, out of a held-out set of 30
  goal: ≥ 90 %
- metric: Wall time for one crystal's Wannier fit, one 16-core CPU node
  goal: ≤ 30 minutes
compute: A CPU node for each crystal. The expensive step is the underlying density functional calculation, which is already done by the user.
starting_points:
- name: Wannier90
  url: https://www.wannier.org
  note: The standard open code for building Wannier functions, and the reference for the fitting method.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many electronic properties of a crystal, such as its conductivity and its optical response, need the bands at many points in the Brillouin zone. A full calculation at every point is too costly. Wannier functions give a compact tight-binding model that reproduces the bands from a small set of calculations, and it can then be evaluated almost for free.

In practice the fit is delicate. The user must choose the starting orbitals, the energy window and the disentanglement settings, and a poor choice gives a model that misses bands or crosses them wrongly. This makes the method hard to use on many crystals without an expert.

The ask is a tool that takes a standard band calculation and produces a Wannier model with no manual input, checks the fit against the full bands, and flags the cases where the fit is poor.

## Why it matters

Computational groups that screen crystals for transport and optical properties would use it on day one. They would run the tool on their list, and use the models to compute conductivity or optical spectra quickly.

## The benchmark

Status: **needed**.

Reference data are full band calculations on crystals from a public database, run with the same settings, which serve as the reference bands. The benchmark keepers hold back a held-out set of 30 crystals with their calculations that are not released to developers. The harness reports the maximum band error inside the window, the fraction of automatic successes, and the time on one 16-core CPU node.

## What exists today

Wannier90 is the standard open code and works well when an expert chooses the starting orbitals and windows. Several research tools automate parts of the choice, but they are tested on small sets and are not widely used. No open tool is known to me that is tested on a large held-out set of crystals with no manual input and reports its own failures.

## Where to start

Begin with a set of simple crystals where the expert choices are known, and find a rule for the starting orbitals from the atomic character of the bands. Test the rule on a held-out set, and count the failures. Add a check that compares the Wannier bands with the full bands and flags any error above the limit. Use the flagged cases to improve the rule, and report which cases still fail.

## What counts

Meeting the target needs the band error, the automatic success rate and the run time together. Partial results are an automatic fit that passes the band error on one class of crystals, and a flag that catches the failures on the rest.
