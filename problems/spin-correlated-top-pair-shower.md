---
id: spin-correlated-top-pair-shower
title: Spin-correlated parton shower for top quark pair production
short: A parton shower that keeps the spin correlations of top quark pairs and their decays, so that the decay products carry the right angular patterns.
field: particle
tags:
- parton-shower
- spin-correlations
- top-quarks
- event-generation
- decays
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Studies of top quark spin and of new physics in top pairs could use showered events where the angular distributions are correct.
target:
- metric: Azimuthal correlation between the two charged leptons from top pair decay, against a fixed-order spin-correlated calculation, relative difference in the bulk
  goal: ≤ 5%
- metric: Jet multiplicity distribution after showering against a reference shower with spin correlations switched off, χ² per bin, using 10⁶ events
  goal: ≤ 1.1× reference
- metric: Wall time for 10⁶ showered top pair events, one 64-core CPU node
  goal: ≤ 4 h
compute: Generation of top pair events and their showers. Validation needs a few million events.
starting_points:
- name: Herwig
  url: https://herwig.hepforge.org
  note: Event generator with spin-correlated showering and top decay.
- name: Pythia
  url: https://pythia.org
  note: Shower used as a comparison for the top pair setup.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Top quarks decay before they hadronize, so their spin is passed on to their decay products. The angular distribution of the leptons from a top pair depends on the spin of both tops, and that correlation is a sensitive probe of the production mechanism. A parton shower that ignores spin correlations gives the wrong angular patterns, even when the total rates are right.

Adding spin correlations to a shower means tracking the spin of each top through the emissions, which is not trivial, since the shower adds radiation in a sequence. The methods also need to handle the decays and the mixing of emissions from the top and the decay products.

The ask is a shower that keeps the spin correlations of a top pair and its decays through the emissions, and reproduces the fixed-order lepton angular correlation in the bulk within the stated tolerance, at the stated cost.

## Why it matters

Measurements of the top quark spin correlation and searches for new physics in top pair events depend on the lepton angular distributions. Correct showered samples are needed to compare these measurements with simulation.

## The benchmark

Status: **needed**.

The reference is a fixed-order calculation with spin correlations for top pair production with decays, and the same cross section settings. The held-out part is a set of kinematic bins chosen after the shower is frozen, including bins with a different top mass. The harness compares the lepton azimuthal correlation with the fixed-order result, checks the jet multiplicity against the reference, and times 10⁶ events on one 64-core CPU node.

## What exists today

Herwig and Pythia include spin correlations for some processes, and matched samples with decays are used in several analyses. Agreement with the fixed-order calculation is good in the bulk, and differences appear in some regions that depend on the shower and decay settings. Full spin-correlated showers with NLO accuracy for top pairs are still under active development.

## Where to start

Generate top pair events at leading order with decays, and check the lepton azimuthal correlation against the fixed-order result. Add the spin correlations in the shower, and compare the correlation before and after showering. Measure the effect on jet multiplicities. Vary the top mass in the held-out bins and check the correlation again.

## What counts

The shower meets the target when the lepton correlation matches the fixed-order calculation within the stated tolerance on the held-out bins, with the jet distributions and timing met. Partial credit goes to a spin-correlated leading-order sample, and to a shower that keeps the correlation for one decay channel.
