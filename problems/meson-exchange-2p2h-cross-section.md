---
id: meson-exchange-2p2h-cross-section
title: Two-particle two-hole neutrino cross sections from meson exchange
short: Some neutrino interactions knock out two nucleons, not one, and this tool computes that contribution with a model of the forces between nucleons.
field: particle
tags:
- two particle two hole
- meson exchange
- neutrino cross section
- nuclear model
- 2p2h
difficulty: 72
benchmark: needed
status: open
reviewed: false
unlocks: The two-nucleon contribution, which is a large source of uncertainty in neutrino energy reconstruction, could be predicted with a physically based model in event generators.
target:
- metric: Agreement of the predicted two-nucleon cross section with a published reference calculation for 10 fresh energy points, measured as the mean relative difference
  goal: ≤ 10 %
- metric: Agreement of the predicted transverse electron-scattering response with measured data on carbon, measured as the mean relative difference over the measured bins
  goal: ≤ 10 %
- metric: Wall time for the cross section on a grid of 10³ energy and kinematic points, one 64-core CPU node
  goal: ≤ 1 h
compute: A cluster of CPU nodes, measured electron-scattering data, and a reference calculation. An attempt is a multi-year effort by a team.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A neutrino can hit a pair of nucleons in a nucleus and knock out both of them, leaving two holes behind. This two-particle two-hole process adds to the single-nucleon cross section, and it changes how the energy of the incoming neutrino must be reconstructed from the outgoing particles. Ignoring it can shift the measured neutrino energy and bias oscillation results.

The process is driven by meson exchange currents between the nucleons, and its size depends on the nuclear model and on the momentum transfer. The calculation is a difficult many-body problem, and the models in use differ in their predictions. Electron-scattering data constrain the transverse part of the response, which is closely related to the neutrino process.

The task is to build a meson-exchange model of the two-nucleon contribution that agrees with the electron data and with a reference calculation for neutrino cross sections.

## Why it matters

Neutrino event generators need the two-nucleon contribution to reproduce the data. On day one, a group could add the model to its generator and see the change in the reconstructed neutrino energy.

## The benchmark

Status: **needed**.

The reference is a published calculation of the two-nucleon neutrino cross section, and measured transverse electron-scattering data on carbon. Ten fresh energy points are chosen after the model is frozen. The harness reports the cross section against the reference and the response against the electron data, and times the grid on one 64-core CPU node.

## What exists today

Meson-exchange models of the two-nucleon contribution have been developed by several theory groups, and they are used in some event generators. Their predictions differ in size and shape, and the electron data constrain only part of the process. A model that is checked against both electron data and neutrino references across the energy range is not yet established.

## Where to start

Implement the simplest meson-exchange current for the transverse response, and compare with the electron data on carbon. Then add the neutrino process, and compare the cross section with the published reference. Check the size of the difference between models that are used in the community, and test the chosen model on energy points selected after it is frozen.

## What counts

A solution meets the target if its cross section agrees with the reference within 10 % and its response agrees with the electron data within 10 %, and it meets the timing goal. Partial credit is given for a model that agrees with the electron data alone, with the neutrino comparison reported.
