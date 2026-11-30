---
id: atmospheric-neutrino-flux-model
title: Three-dimensional atmospheric neutrino flux predictions
short: Cosmic rays hitting the upper atmosphere produce neutrinos, and this tool predicts their flux in direction and energy for underground detectors.
field: particle
tags:
- atmospheric neutrinos
- cosmic rays
- flux model
- air shower
- monte carlo
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Atmospheric neutrino analyses could use a flux prediction that is consistent in direction and energy, which would improve the measurement of oscillation at high energy.
target:
- metric: Agreement of the predicted flux with the published flux of one reference model, averaged over the energy and direction bins, measured as the mean relative difference
  goal: ≤ 5 %
- metric: Agreement of the predicted ratio of muon to electron neutrino fluxes with measured values from a published analysis, measured in units of the stated uncertainty
  goal: ≤ 1σ
- metric: Wall time for the full flux table on one 64-core CPU node
  goal: ≤ 24 h
compute: A CPU cluster, a cosmic-ray model with air-shower simulation, and the published flux tables for comparison. An attempt is a year or more of work by a team.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When high-energy cosmic rays hit the upper atmosphere, they make showers of particles. Pions and kaons in these showers decay into neutrinos. The neutrinos reach the ground from all directions, with energies from tens of MeV to many TeV. Underground detectors record them, and their flux is one of the main inputs to atmospheric neutrino oscillation studies.

The flux depends on the cosmic-ray spectrum and composition, on the air density profile, and on the hadronic interactions in the showers, which are not measured well at the highest energies. Published fluxes differ by a few percent to tens of percent, and the differences matter for the mass ordering analyses that depend on the ratio of flavours.

The task is to build a tool that predicts the atmospheric neutrino flux in energy and direction, with a stated uncertainty, and that agrees with a reference flux and with measured flavour ratios.

## Why it matters

Atmospheric neutrino analyses use the flux prediction to model their event rates. On day one, a group could enter a new cosmic-ray model and see the change in the flux it predicts.

## The benchmark

Status: **needed**.

The reference is a published flux table from one reference model, and the measured muon-to-electron flavour ratio from a published analysis. The cosmic-ray inputs for the final test are chosen after the tool is frozen. The harness reports the flux against the reference table and the flavour ratio against the measured value.

Timing is measured on one 64-core CPU node for the full flux table.

## What exists today

Several groups publish three-dimensional flux predictions, and their results are used by experiments. Their differences reflect the choice of cosmic-ray model and the hadronic interaction model, and the high-energy uncertainties are large. An open flux tool with a stated uncertainty that is checked against the published tables is not yet standard.

## Where to start

Reproduce the published flux table for one reference model, using a simplified air-shower model for one direction. Check the energy spectrum against the reference. Then extend to all directions, and add the flavour ratio check. Measure the effect of the hadronic model on the flux, and state the uncertainty. Test the tool on inputs chosen after it is frozen.

## What counts

A solution meets the target if its flux agrees with the reference within 5 %, its flavour ratio agrees with the measurement within 1σ, and it meets the timing goal. Partial credit is given for a tool that reproduces the reference flux at one zenith angle, with the full sky reported.
