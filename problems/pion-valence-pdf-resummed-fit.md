---
id: pion-valence-pdf-resummed-fit
title: Pion valence distribution from Drell-Yan data with resummation
short: A fit of the pion's quark distribution from Drell-Yan and related data, including the soft gluon effects needed for a reliable result.
field: particle
tags:
- pion-structure
- drell-yan
- resummation
- parton-distributions
- fitting
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: The pion's valence quark distribution would be known well enough to test lattice predictions and to inform theory of the strong force at low mass.
target:
- metric: χ² per point on withheld Drell-Yan data sets, against a reference pion fit on the same sets
  goal: ≤ 1.2× reference
- metric: Ratio of valence momentum fraction at the stated scale, relative difference against a published reference
  goal: ≤ 3%
- metric: Time for one full fit with 200 replicas on one 64-core CPU node
  goal: ≤ 24 h
compute: Each fit needs resummed cross sections across many kinematic bins and many replicas. Mostly CPU work.
starting_points:
- name: NNPDF
  url: https://github.com/NNPDF/nnpdf
  note: Open fitting framework that can be adapted for meson data.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The pion is the lightest meson and it is made of a quark and an antiquark. Its quark distributions are harder to pin down than the proton's, because the data are scarce and most come from old Drell-Yan experiments that used pion beams on nuclear targets. The fits must also deal with large soft gluon effects near threshold, which require resummation of logarithms to be reliable.

Fits to these data use different parametrizations and resummation schemes, and the spread between published pion fits is large at large momentum fraction. Nuclear corrections and the choice of target add to the uncertainty.

The ask is a fit of the pion's valence distribution that includes resummed Drell-Yan cross sections, uses a stated nuclear correction, and passes a test on withheld data at the level of a reference fit.

## Why it matters

The pion's valence distribution sets the baseline for meson structure. Lattice calculations of the pion's structure are compared with it, and it is used in models of the strong force at low energy.

## The benchmark

Status: **needed**.

The benchmark uses published Drell-Yan data sets from pion-induced processes, with a fixed split between fit and test data. The held-out part is a set of data not used in the reference fit, released after the method is frozen. The harness computes χ² on the held-out sets, compares the valence momentum fraction with a reference fit, and records wall time on a 64-core CPU node.

## What exists today

Several groups have published pion PDF fits, including ones that use older Drell-Yan data and modern resummation. Results differ at large momentum fraction, and the nuclear correction is a leading source of disagreement. Public code for the complete pipeline is limited, and few groups reproduce each other's fits.

## Where to start

Reproduce a published pion fit on a single Drell-Yan data set, using the same resummation scheme. Check the χ² and the valence distribution against the published result. Add a second data set and a stated nuclear correction, and measure the sensitivity to each choice. Then test on a data set held back from the fit.

## What counts

The fit meets the target if its χ² on the withheld data is within the stated factor of the reference and its valence fraction matches within the stated tolerance. Partial credit goes to a reproduced published fit on one data set, and to a sensitivity study that quantifies the nuclear correction.
