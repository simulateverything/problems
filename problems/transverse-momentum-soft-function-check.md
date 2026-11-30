---
id: transverse-momentum-soft-function-check
title: Soft-function and TMD evolution code checked on Drell-Yan transverse momentum
short: A code that evolves transverse momentum dependent distributions and reproduces the transverse momentum spectrum of lepton pairs at high precision.
field: particle
tags:
- tmd
- drell-yan
- soft-function
- resummation
- perturbative-qcd
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Predictions for the transverse momentum of Drell-Yan pairs and Higgs bosons would be fast enough for fits, and their uncertainties would be stated consistently.
target:
- metric: Drell-Yan transverse momentum spectrum at NNLL against a reference resummation code, relative difference over the stated range
  goal: ≤ 1%
- metric: Agreement of the spectrum with measured data at the stated invariant mass, χ² per point against the reference code
  goal: ≤ 1.1× reference
- metric: Wall time for one spectrum on one 64-core CPU node
  goal: ≤ 1 s
compute: Evaluating one spectrum is quick. Validation runs over many kinematic bins and scale choices.
starting_points:
- name: LHAPDF
  url: https://lhapdf.hepforge.org
  note: Standard library for the PDF inputs needed by the spectrum calculation.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When two protons collide and produce a lepton pair or a Higgs boson, the transverse momentum of the pair is small, but its spectrum is sensitive to soft and collinear gluon radiation. Resummation organizes these large logarithms into a series that can be evaluated. The result depends on transverse momentum dependent distributions, which extend the PDFs to include the momentum transverse to the beam, and on a soft function that is computed separately.

Codes implementing this resummation differ in the way they combine the pieces, and the spectrum at low transverse momentum is sensitive to these choices. Speed matters because fits and predictions call the code many times.

The ask is a code that evaluates the spectrum at the stated order, reproduces a reference resummation code within the stated tolerance, and matches measured spectra within the limit set by the reference.

## Why it matters

Precision measurements of the W and Z bosons and of the Higgs boson use the transverse momentum spectrum. Predictions with controlled uncertainties are needed to extract the W mass and to fit the TMD distributions themselves.

## The benchmark

Status: **needed**.

The reference is an established resummation code run at the same order and with the same scale choices. Measured spectra from published Drell-Yan experiments serve as the comparison data. The held-out part is a set of spectra at invariant masses not used in the validation, chosen after the code is frozen. The harness reports the relative difference from the reference and the χ² with the measured data. Reference hardware is one 64-core CPU node.

## What exists today

Several public and private codes compute the Drell-Yan transverse momentum spectrum at high order. They agree well in the bulk of the range, and differ mainly in the non-perturbative and low-momentum regions. Speed is adequate for single predictions, but fits that require many calls remain expensive.

## Where to start

Reproduce the spectrum from a reference code at one invariant mass and one collision energy. Check the scale dependence and the matching to fixed order at large transverse momentum. Then compare with a published measured spectrum, and fit the non-perturbative parameter with a stated rule. Test the held-out invariant mass last.

## What counts

The code meets the target if its spectrum matches the reference to the stated tolerance and the measured data within the reference's χ², at the stated timing. Partial credit goes to a correct spectrum at fixed order, and to a validated code at a single invariant mass.
