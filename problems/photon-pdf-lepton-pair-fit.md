---
id: photon-pdf-lepton-pair-fit
title: Photon parton distribution from lepton-pair production data
short: A fit of the photon's content inside the proton, which matters at high energy and is constrained by a handful of measurements.
field: particle
tags:
- photon-pdf
- lepton-pairs
- electroweak-corrections
- parton-distributions
- collider-physics
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: High-energy predictions for processes that involve photons inside protons would have a measured input and a stated uncertainty.
target:
- metric: Photon distribution at a stated momentum fraction and scale, relative difference against a published reference fit
  goal: ≤ 10%
- metric: χ² per point on withheld lepton-pair cross sections, against the reference fit
  goal: ≤ 1.1× reference
- metric: Wall time for the full fit with 100 replicas on one 64-core CPU node
  goal: ≤ 12 h
compute: Fits use convolutions over several data sets, with each replica needing many cross section evaluations. CPU work.
starting_points:
- name: LHAPDF
  url: https://lhapdf.hepforge.org
  note: Standard library for storing the photon-containing PDF sets.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Protons contain photons as well as quarks and gluons. The photon content is small, but at high energy it becomes significant, and it affects predictions for processes with large invariant mass. The photon distribution is not well measured, and most current sets rely on models or on a small number of data sets from lepton-pair production.

Describing the photon in a fit needs care. Electroweak corrections, lepton-pair kinematics and the photon's own evolution all enter. Different published sets disagree by a sizeable amount in some regions, and the uncertainties depend on the choice of data.

The ask is a fit of the photon distribution that uses lepton-pair production data, includes electroweak effects, and returns a set with replica uncertainties that passes a test on withheld cross sections.

## Why it matters

High-mass searches at the LHC and studies of photon-initiated processes use the photon distribution. A measured input removes a model assumption and lowers the uncertainty on these predictions.

## The benchmark

Status: **needed**.

The benchmark uses published lepton-pair production cross sections at colliders, with a fixed split between fit and test sets. The held-out part is a set of measurements released after the fit method is frozen. The harness compares the photon distribution with a reference set and computes χ² on the withheld data. Reference hardware is one 64-core CPU node.

## What exists today

Several PDF sets include a photon distribution, based on models or on limited fits. The sets differ in the high-momentum region. Lepton-pair data are used in some fits, but a systematic study of their constraining power has been limited. Electroweak corrections are included in recent work, and their impact is still debated.

## Where to start

Reproduce one published photon PDF on the same data set, and check the cross section agreement. Add the electroweak corrections with a stated scheme, and measure the change in the photon distribution. Test the fit with two data selections. Then check the held-out cross sections.

## What counts

The fit meets the target if the photon distribution is within the stated tolerance of the reference and the withheld χ² meets the limit. Partial credit goes to a reproduced photon distribution on one data set, and to a quantified effect of the electroweak corrections.
