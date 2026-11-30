---
id: full-neutrino-event-generator-lar
title: A complete neutrino event generator for liquid-argon detectors
short: A neutrino event generator produces simulated interactions with all their particles, and this tool does so for the argon detectors that record neutrinos in accelerator beams.
field: particle
tags:
- event generator
- neutrino
- liquid argon
- cross section
- monte carlo
difficulty: 85
benchmark: needed
status: open
reviewed: false
unlocks: Liquid-argon experiments could use one generator with all interaction channels and final-state effects checked, instead of combining several models with uncertain overlaps.
target:
- metric: Agreement of the predicted muon-neutrino charged-current cross section with the published reference for 10 fresh energies from 0.5 to 10 GeV, measured as the mean relative difference
  goal: ≤ 10 %
- metric: Agreement of the predicted final-state particle multiplicity and momentum distributions with measured neutrino-argon data, measured as the χ² per bin divided by the number of bins
  goal: ≤ 2
- metric: Wall time for 10⁶ events on one 64-core CPU node
  goal: ≤ 48 h
compute: A cluster of CPU nodes, measured neutrino-argon data where available, and a set of reference cross section calculations. An attempt is a multi-year effort by a team.
starting_points:
- name: GENIE
  url: https://github.com/GENIE-MC/Generator
  note: An open neutrino event generator, which provides the framework and a reference for a full generator.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A neutrino event generator produces simulated neutrino interactions, with the outgoing particles and their energies and angles. Experiments use these events to design their detectors and to build the models that turn measured events into neutrino energy. Every interaction channel, from quasielastic scattering to resonance and deep inelastic production, must be included with its nuclear effects.

The generator must also model what happens to the particles as they leave the nucleus. Their collisions in the nucleus change the number and type of particles that escape, and this changes what the detector sees. Different generators make different choices for these effects, and the differences are a major source of systematic uncertainty.

The task is to build a complete event generator for liquid-argon detectors, with all channels and final-state effects, that agrees with published cross sections and with measured neutrino-argon data.

## Why it matters

Liquid-argon experiments use the generator to design their analyses and to estimate the systematic uncertainties of their measurements. On day one, a group could run its event sample through the generator and compare the predicted distributions with its own data.

## The benchmark

Status: **needed**.

The reference is the published cross sections for the charged-current muon-neutrino channel, and measured neutrino-argon data where they are available. The final checks use events generated after the generator is frozen, and cross sections at energies chosen after the freeze. The harness reports the cross section against the reference, and the distributions against the measured data.

Timing is measured on one 64-core CPU node for 10⁶ events.

## What exists today

GENIE and other generators are used by many experiments. They cover the main channels and include final-state effects, and their results are widely compared. Their predictions differ in the transition region and in the final-state effects, and the agreement with argon data is not uniform. A single generator that is checked against published cross sections and argon data across all channels is not yet established.

## Where to start

Start with the quasielastic channel and the published cross section for the muon-neutrino charged-current process, and check the generator on it. Add the resonance and deep inelastic channels one at a time, and compare each with the reference. Then add final-state effects, and compare the outgoing particle distributions with the measured argon data. Test the complete generator on events generated after it is frozen.

## What counts

A solution meets the target if its cross section agrees within 10 %, its distributions agree with the argon data within χ² per bin of 2, and it meets the timing goal. Partial credit is given for a generator that meets the cross section goal for the quasielastic and resonance channels, with the deep inelastic channel and final-state effects reported.
