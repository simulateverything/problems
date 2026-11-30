---
id: neural-parton-shower-emulator
title: Neural emulator of a parton shower for fast showered events
short: A learned model that produces showered collider events from hard parton configurations, as a fast replacement for the step-by-step shower.
field: particle
tags:
- parton-shower
- emulator
- neural-networks
- event-generation
- surrogate
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Showered samples could be produced at a speed that makes shower variations and large simulated datasets routine, without a shower in the loop.
target:
- metric: Jet multiplicity and jet transverse momentum distributions against a reference shower on the same hard events, χ² per bin over 20 bins, 10⁶ events
  goal: ≤ 1.2× reference shower
- metric: Average number of jets above 30 GeV, relative difference against the reference shower
  goal: ≤ 2%
- metric: Time to produce 10⁶ showered events, one H100 GPU, against the reference shower on one 64-core CPU node
  goal: ≤ 0.05× reference time
compute: Training on several million reference showered events. Generation is fast once trained.
starting_points:
- name: Pythia
  url: https://pythia.org
  note: Shower used to produce the reference events for training and tests.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A parton shower adds many soft and collinear emissions to a hard event, one after another, and each step depends on the history of the previous ones. This sequence is what makes showering slow and hard to vectorize. The result is a set of final-state particles whose distributions depend on the shower settings in a smooth way.

A neural emulator can produce the final state directly from the hard event, without following the steps, if it learns the joint distribution of the emissions. The difficulty is in the variable number of particles, in the infrared-sensitive tails, and in the conservation of energy and momentum, which a generative model does not obey by construction.

The ask is an emulator that produces showered events from hard configurations, reproduces the reference shower's jet distributions within the stated χ², and runs at the stated fraction of the shower's time.

## Why it matters

Showering is a large part of the cost of simulating events, and the emulator would let groups produce larger samples and more variations of the shower settings for the same budget.

## The benchmark

Status: **needed**.

The reference is an established shower on the same hard events, at fixed settings, for a set of processes such as Drell-Yan plus jets. The held-out part is a set of hard events from a process not used in training, generated after the emulator is frozen. The harness compares jet distributions, the average number of jets and the conservation of energy and momentum, and times generation on one H100 GPU against the reference on one 64-core CPU node.

## What exists today

Neural and generative models have been studied for parts of the shower, such as individual splittings, and for full showered events at a research level. Their agreement with the reference is good in the bulk of the distributions, with differences in the tails and in the number of soft jets. Full emulators for general processes and conservation of momentum by construction are still open.

## Where to start

Train an emulator on showered events for a fixed hard configuration of two jets, and compare the jet multiplicity with the reference. Add a variable number of jets with a stated output format, and check energy and momentum conservation. Test the held-out process as the last step, and vary the shower settings to check the emulator responds correctly.

## What counts

The emulator meets the target if its jet distributions match the held-out reference within the stated χ² and its speed is met. Partial credit goes to an accurate jet multiplicity for one hard process, and to an emulator that conserves energy and momentum within a stated tolerance.
