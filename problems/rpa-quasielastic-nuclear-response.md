---
id: rpa-quasielastic-nuclear-response
title: Nuclear response for quasielastic neutrino scattering with correlations
short: A neutrino that knocks out a nucleon from a nucleus is affected by how the nucleons interact, and this tool computes that effect for the materials used in detectors.
field: particle
tags:
- quasielastic scattering
- nuclear response
- random phase approximation
- neutrino cross section
- nuclear physics
difficulty: 62
benchmark: needed
status: open
reviewed: false
unlocks: Cross section predictions for detector materials could include nucleon correlations, which would reduce a major source of model uncertainty in oscillation measurements.
target:
- metric: Agreement of the predicted electron-scattering response with measured inclusive electron-scattering data on carbon and argon, measured as the mean relative difference over the measured bins
  goal: ≤ 10 %
- metric: Agreement of the predicted muon-neutrino cross section per nucleon with a published reference calculation for 10 fresh energy points, measured as the mean relative difference
  goal: ≤ 5 %
- metric: Wall time for the response on a grid of 10³ momentum and energy points, one 64-core CPU node
  goal: ≤ 1 h
compute: A cluster of CPU nodes, measured electron-scattering data, and a reference calculation of the nuclear response. An attempt is a year or more of work by a team.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When a neutrino interacts with a nucleus and knocks out a nucleon, the nucleons in the nucleus are not free. Their motion and their mutual interactions change how many nucleons are knocked out at each momentum transfer. This is described by a response function, which is measured by electron scattering and is needed to predict neutrino cross sections.

Simple models treat the nucleons as independent, and they miss the collective effects. Including these correlations requires solving a many-body problem, which is slow and needs an approximation that holds over a wide range of momenta. The approximation must also be checked against electron data, which constrains the response directly.

The task is to build a nuclear response model that includes the correlations for carbon and argon, agrees with the electron-scattering data, and gives cross sections that agree with a published reference.

## Why it matters

Neutrino experiments use these cross sections to convert measured events into neutrino energy and flavour information. On day one, a group could compare its cross section model with one that includes the correlations, and see the change in its predicted event rates.

## The benchmark

Status: **needed**.

The reference is measured inclusive electron-scattering data on carbon and argon, and a published reference calculation of the neutrino cross section. Ten fresh energy points are chosen after the model is frozen. The harness reports the response against the electron data and the cross section against the reference.

Timing is measured on one 64-core CPU node for the full response grid.

## What exists today

Random phase approximation and related many-body models are used in several neutrino cross section calculations, and they reproduce electron data reasonably well in some regions. They are complex to implement and require careful handling of the nuclear model. A response model that is accurate across the quasielastic region for argon and carbon, and that is checked against electron data, is not yet established.

## Where to start

Start with a free Fermi gas response for carbon and compare it with the electron data. Then add a simple correlation model in the random phase approximation, and check the response in the peak region. Extend to argon, and compare the cross sections with the published reference. Check the timing on the full grid, and test on energy points chosen after the model is frozen.

## What counts

A solution meets the target if its response agrees with the electron data within 10 %, its cross section agrees with the reference within 5 %, and it meets the timing goal. Partial credit is given for a response model that agrees with carbon data, with argon reported.
