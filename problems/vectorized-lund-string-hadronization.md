---
id: vectorized-lund-string-hadronization
title: Vectorized Lund string hadronization for high-multiplicity events
short: A fast code that turns the coloured partons of a collision event into observed hadrons using the Lund string model.
field: particle
tags:
- hadronization
- lund-string
- event-generation
- vectorization
- strong-force
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Hadronization would stop being a bottleneck for events with many particles, and the hadron level of a sample could be produced at the rate of the rest of the chain.
target:
- metric: Charged-particle multiplicity and transverse momentum distributions against a reference hadronization at the same parameters, χ² per bin over 20 bins, 10⁶ events
  goal: ≤ 1.1× reference
- metric: Throughput for hadronizing 10⁶ events with 100 partons each, one 64-core CPU node
  goal: ≥ 5× the reference
- metric: Conservation of energy, momentum and flavour per event after hadronization
  goal: ≤ 10⁻⁶ GeV
compute: Hadronization is cheap per event, and most of the work is validation at many events.
starting_points:
- name: Pythia
  url: https://pythia.org
  note: Reference implementation of the Lund string model.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

After the parton shower, the partons are coloured and move apart, and the strong force binds them into hadrons. The Lund string model describes this as a string stretched between colour-connected partons that breaks into hadrons at random points. The string breaks are sampled with probabilities set by the energy and by a few tuned parameters, and the procedure is repeated until all the energy is used.

The method is well established, but it is sequential along each string, and the bookkeeping of colour connections is complicated when many partons are present. Vectorizing the procedure is hard, and the output has to keep energy and flavour conserved exactly.

The ask is a hadronization code that runs in vectorized form on a CPU, reproduces the reference's hadron distributions within the stated χ², and conserves energy, momentum and flavour.

## Why it matters

Every simulated collider event passes through hadronization before it reaches the detector simulation. Faster hadronization removes one of the costs that scale with the number of particles in high-multiplicity events.

## The benchmark

Status: **needed**.

The reference is the hadronization of an established generator at fixed parameters, on the same parton-level events. The held-out part is a set of parton configurations from processes not used in development, with events generated after the code is frozen. The harness compares charged-particle multiplicities and transverse momentum distributions, checks conservation, and times the hadronization of 10⁶ events on one 64-core CPU node.

## What exists today

The Lund string model is the basis of the hadronization in the Pythia generator, and it is well tested against data. Other models, such as cluster hadronization in Herwig, are also established. Vectorized versions exist for parts of the string procedure, but a fully vectorized and validated hadronization with the same physics is not commonly available.

## Where to start

Implement a single string breaking with the Lund fragmentation function on the CPU, and compare the hadron spectrum with the reference for a two-parton event. Extend to many strings, and check the conservation at each step. Vectorize the breaking step across events, and measure the throughput as the batch grows.

## What counts

The code meets the target when its distributions match the reference within the stated χ², and the throughput and conservation meet the stated limits. Partial credit goes to a correct single-string hadronization, and to a vectorized version that conserves energy and flavour.
