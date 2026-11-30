---
id: electroweak-parton-shower
title: Electroweak parton shower with photon and W and Z emission
short: A parton shower that adds photon and weak boson emissions to collider events, which matter at high energy where logarithms grow large.
field: particle
tags:
- electroweak-shower
- parton-shower
- photon-emission
- sudakov-logarithms
- event-generation
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: High-energy predictions for W and Z production in the tails of distributions would include the electroweak corrections, with the showers handled consistently.
target:
- metric: Electroweak Sudakov suppression of the transverse momentum tail of a Z boson, against a fixed-order electroweak calculation at the same scale, relative difference in the tail
  goal: ≤ 5%
- metric: Photon emission rate in lepton pairs against a reference fixed-order result, relative difference over the stated mass range
  goal: ≤ 3%
- metric: Wall time for 10⁶ showered events with electroweak emissions, one 64-core CPU node
  goal: ≤ 6 h
compute: Validation on a few million events. Fixed-order electroweak reference calculations are also needed.
starting_points:
- name: Herwig
  url: https://herwig.hepforge.org
  note: Event generator that includes electroweak emission in its showers.
- name: Sherpa
  url: https://sherpa-team.gitlab.io
  note: Generator that includes photon emission from charged leptons.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Parton showers add gluon emissions, and at high energy they also need photon and weak boson emissions. These are suppressed by the coupling, but at energies of a few hundred GeV and above their logarithms become large, and they change the tails of transverse momentum distributions. Standard showers do not include them, so the tails of many electroweak predictions are incomplete.

Adding electroweak emissions to a shower needs a consistent treatment of the mass of the weak bosons, of the photon's coupling to the leptons and of the mixing between emissions. The results depend on the treatment of the boson masses, and on how the shower and the fixed-order calculation are combined.

The ask is a shower with photon and weak boson emissions that reproduces the electroweak Sudakov suppression in the tails of a Z boson's transverse momentum and the photon emission rate in lepton pairs, within the stated tolerance.

## Why it matters

Precision measurements of the W mass and tests of the Standard Model at high energy depend on the electroweak tails of distributions. Showers with these emissions are used to estimate the size of the corrections in searches for new physics at high mass.

## The benchmark

Status: **needed**.

The reference is a fixed-order electroweak calculation for Z boson production and lepton pairs at the stated scales, with a published photon emission rate. The held-out part is a set of energies and mass ranges not used in tuning, chosen after the shower is frozen. The harness compares the tails and photon emission rates with the fixed-order results and times 10⁶ events on one 64-core CPU node.

## What exists today

Some general-purpose generators include photon emission from charged particles and parts of electroweak showering. Full electroweak showers with a consistent treatment of the boson masses are in active development, and their agreement with fixed-order calculations is good in the logarithmic region. Their interplay with the QCD shower and with matching is still a focus of study.

## Where to start

Implement photon emission from a lepton pair in a simple shower, and compare the emission rate with the fixed-order result. Add the Z boson transverse momentum tail, and check the Sudakov suppression at one energy. Extend to the W boson, and vary the boson mass treatment to measure the sensitivity. Test the held-out energies last.

## What counts

The shower meets the target when the tails and photon rates match the held-out fixed-order results within the stated tolerance at the stated cost. Partial credit goes to correct photon emission from a lepton pair, and to a Sudakov tail that matches the fixed-order result at one energy.
