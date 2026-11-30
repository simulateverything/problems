---
id: spin-correlated-tau-decays-chain
title: Spin-correlated tau lepton decays in generator chains
short: A tool that keeps the polarization of tau leptons through their decays inside a generator chain, so that decay products have the correct angles.
field: particle
tags:
- tau-leptons
- spin-correlations
- decays
- event-generation
- polarization
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Analyses that use tau decay angles, such as tests of tau polarization, could use showered samples without losing the correlations.
target:
- metric: Tau polarization and decay angle distributions against a fixed-order calculation for Z to tau pairs, relative difference in the bulk
  goal: ≤ 2%
- metric: Branching fractions of tau decay channels against the measured values, relative difference
  goal: ≤ 0.5%
- metric: Wall time to decay 10⁶ tau pairs, one laptop CPU
  goal: ≤ 5 min
compute: Decays are cheap. The work is in validation and in the matching of the decay chain to the production step.
starting_points:
- name: Pythia
  url: https://pythia.org
  note: Generator with tau decays and spin handling in its chain.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Tau leptons decay before they reach a detector, and the angles of their decay products depend on their polarization. The polarization in turn depends on how the tau was produced, for example from a Z boson or a W boson. A generator chain that does not pass the spin information from the production to the decay gives the wrong angles, and the error appears in observables that analyses use to separate signal from background.

Keeping the spin correlations means carrying the tau's spin state from the hard process to the decay matrix elements. The decay matrices for each channel are known, but the implementation needs care with the decay ordering and with the treatment of intermediate particles.

The ask is a tool that keeps the tau polarization through the decays in a generator chain, reproduces the fixed-order angular distributions for Z to tau pairs, and keeps the branching fractions at the measured values.

## Why it matters

Tau decay angles are used to test the lepton couplings of the Z and W bosons and to separate signal from background in searches for new particles that decay to tau pairs. Correct decays are needed for these tests.

## The benchmark

Status: **needed**.

The reference is a fixed-order calculation of Z to tau pair production with polarization-dependent decay distributions, and the measured tau branching fractions from a public compilation. The held-out part is a second production process, such as W to tau neutrino, not used in development. The harness compares polarization and angle distributions with the fixed-order result, checks the branching fractions, and times the decays on a laptop CPU.

## What exists today

Standard generators include spin-correlated tau decays in their default chains, using matrix elements for each channel. Validation against fixed-order results is good for the main channels, and some tools also handle the polarization from different production processes. Coverage of rare channels and the handling in complex chains remain areas for checks.

## Where to start

Generate Z to tau pairs without decays, and compute the tau polarization from the production. Add the decays with spin correlations, and compare the decay angles with the fixed-order result. Check the branching fractions against the measured values. Then test a W to tau production chain as the held-out case.

## What counts

The tool meets the target when the angular distributions and branching fractions match the held-out references within the stated tolerance at the stated speed. Partial credit goes to correct spin-correlated decays for one channel, and to a branching fraction check that matches the measured values for the main channels.
