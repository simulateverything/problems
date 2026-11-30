---
id: neutron-skin-polarizability-symmetry-energy
title: Symmetry energy inference from neutron skins and dipole polarizability
short: A method that combines measured neutron skin thicknesses and dipole response of heavy nuclei to pin down how neutron and proton matter differ.
field: nuclear
tags:
- symmetry-energy
- neutron-skin
- dipole-polarizability
- nuclear-matter
- bayesian
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Nuclear physicists and neutron star modellers could share one symmetry energy constraint, with the nuclear data and the stellar data consistent with each other.
target:
- metric: Predicted neutron skin thickness vs measured values for 6 held-out heavy nuclei, mean absolute error
  goal: ≤ 0.03 fm
- metric: Predicted dipole polarizability vs measured values for the same 6 nuclei, mean relative error
  goal: ≤ 5 %
- metric: Wall time for one inference over 10⁵ parameter samples, one 8-core CPU node
  goal: ≤ 2 h
- metric: 'Coverage: fraction of the 6 held-out measurements inside the 90 % interval for the slope parameter'
  goal: ≥ 5 of 6
compute: A model evaluation for each parameter sample, which is cheap for a simple density functional, with a few hundred thousand samples in total.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The neutron skin of a heavy nucleus is the extra thickness of its neutron layer over its proton layer. The dipole polarizability measures how easily the nucleus oscillates. Both depend on the symmetry energy, which says how the energy of nuclear matter changes when neutrons replace protons. Measured values for the skin and the polarizability are now available for several heavy nuclei, and they can be used together. The ask is an open inference method that uses both measurements to constrain the symmetry energy. It must predict held-out nuclei correctly, and it must report the uncertainty clearly, so that the result can be compared with neutron star data.

## Why it matters

Nuclear physicists and neutron star modellers use the symmetry energy as a key input. On day one, a user feeds new skin or polarizability data into the method and gets an updated constraint on the symmetry energy.

## The benchmark

Status: **needed**.

Reference values are published measured neutron skins and dipole polarizabilities for heavy nuclei from public experiments. Six nuclei form a blind, held-out set kept by benchmark keepers, and the author does not see their values. The harness compares predicted skins and polarizabilities on those nuclei, checks interval coverage, and times one inference on an 8-core CPU node.

## What exists today

Constraints on the symmetry energy from neutron skins and polarizabilities have been published, and they agree with each other within their uncertainties. The results depend on the choice of model and on how the two measurements are combined. A documented, reusable method with held-out tests is not yet common.

## Where to start

Use one simple energy density functional with the symmetry energy as a parameter. Fit the neutron skins of four nuclei, and predict the polarizabilities of two others. Check the predictions against the measured values. Then extend to the blind set, and record the uncertainty on each result.

## What counts

Meeting the target means passing all four lines on the blind set. Partial credit goes to a method that predicts the skins within 0.05 fm on held-out nuclei and reports a documented constraint on the slope parameter.
