---
id: two-band-eliashberg-mgb2-type-solver
title: A two-band Eliashberg solver for MgB2-type superconductors
short: A solver for superconductors with two electron bands and two gaps, the case of MgB2, checked against its measured transition temperature.
field: quantum-matter
tags:
- two-band
- eliashberg
- mgb2
- multiband-superconductivity
- critical-temperature
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Researchers could predict the transition temperature and gap sizes of other multiband metals, not just single-band ones.
target:
- metric: Transition temperature of MgB₂ at its ambient-pressure structure, against the measured value, absolute error
  goal: ≤ 2 K
- metric: Ratio of the two superconducting gaps at low temperature for MgB₂, against the measured ratio, absolute error
  goal: ≤ 0.5
- metric: Transition temperature for 6 held-out two-band metals, against measured values, mean relative error
  goal: ≤ 15%
- metric: Licence
  goal: OSI-approved, builds from source
compute: Minutes per material on a laptop CPU, given the electron-phonon input.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Magnesium diboride superconducts at a surprisingly high temperature for a simple metal. Its electrons occupy two bands, and each band gets its own superconducting gap. The two gaps are linked through the coupling between bands, and a single-band theory cannot describe them both.

Two-band Eliashberg theory handles this by solving coupled equations for the two gaps. The inputs are the coupling matrix between and within the bands, and the results depend on how well those are known.

The task is to write a two-band Eliashberg solver that takes the coupling inputs for a metal with two bands and returns the transition temperature and the two gaps. It must match the measured transition temperature and gap ratio of MgB₂, and give reasonable results on held-out two-band metals.

## Why it matters

Theorists and materials scientists studying multiband metals would use it on day one to test whether a proposed two-band material is likely to superconduct at a useful temperature.

## The benchmark

Status: **needed**.

The reference for MgB₂ is its measured transition temperature and two-gap ratio. The six held-out two-band metals are chosen by the benchmark keepers after the solver is frozen, and their measured transition temperatures are the reference. Reference hardware is one 8-core CPU node. The harness reports the errors on both tests and the run time.

## What exists today

Two-band Eliashberg calculations for MgB₂ are established and reproduce its transition temperature and gap structure well. The method has been applied to a few other two-band metals. A general open solver with a documented test on held-out multiband metals is not standard.

## Where to start

Set up the coupled gap equations for MgB₂ with its published coupling matrix, and check the transition temperature. Add the two-gap ratio at low temperature and compare with the measured value. Then apply the solver to the held-out two-band metals with the same settings, and record where it fails.

## What counts

Meets the target if the MgB₂ temperature, gap ratio and held-out tests hold. Partial credit goes to the MgB₂ transition temperature within 5 K and to a two-gap solution that matches the known gap ordering.
