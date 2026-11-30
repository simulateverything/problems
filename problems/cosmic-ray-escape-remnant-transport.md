---
id: cosmic-ray-escape-remnant-transport
title: Escape of cosmic rays from supernova remnants
short: A model of how fast particles leave a remnant and spread into the surrounding galaxy.
field: astrophysics
tags:
- cosmic-rays
- particle-escape
- supernova-remnants
- transport
- galactic-medium
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Models of cosmic-ray spread through the Galaxy could start from realistic escape rates, which changes the cosmic-ray spectrum and composition observed at Earth.
target:
- metric: Escaping particle spectrum at the remnant edge vs a kinetic transport reference, energies 10 GeV–1 PeV
  goal: within 20%
- metric: Escape time for protons of 1 TeV vs the same reference, relative error
  goal: ≤ 25%
- metric: Wall time for one remnant over its full lifetime, one 32-core CPU node
  goal: ≤ 1 h
compute: One model is an hour on a CPU node. Parameter studies take a few CPU-weeks on a cluster.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Particles are accelerated at a remnant's shock, but they must also leave the remnant to contribute to cosmic rays in the Galaxy. The escape depends on how fast they diffuse upstream, how the shock weakens over time, and how the turbulence around the remnant develops. Early in a remnant's life, the highest energy particles escape first, and this changes the spectrum that reaches the Galaxy. Kinetic transport models handle this but are slow and rely on assumptions about turbulence. The task is to build an escape model that tracks the particle spectrum at the remnant edge over the lifetime of the remnant, reproduces a kinetic reference for a range of energies, and runs fast enough for population studies.

## Why it matters

Teams that model how cosmic rays fill the Galaxy need the spectrum each remnant injects and when it escapes. A model that tracks escape across a remnant's life sets those inputs without guessing.

## The benchmark

Status: **needed**.

The reference is kinetic transport calculations of particle escape from remnants at several ages and shock strengths, with published turbulence assumptions. Remnant conditions not used in calibration are chosen after the model is frozen. The harness reports the spectral errors at the edge, the escape time error for protons, and the time for one lifetime on a 32-core node.

## What exists today

Analytic escape models and kinetic transport calculations exist for individual remnants. Analytic models ignore the time-dependent shock, and kinetic calculations depend on the assumed turbulence level. Few models are tested across remnant ages and energies with a common reference.

## Where to start

Begin with a remnant at one age and a fixed shock strength. Compute the escaping spectrum with an analytic escape law and compare with the kinetic reference at one energy. Add the time dependence of the shock, then the energy range. Check the escape time for protons before extending.

## What counts

Meeting the target means matching the reference escaping spectrum to within 20%, proton escape times within 25%, and one lifetime in an hour on a 32-core node. Partial credit goes to a model that meets the spectrum target at one remnant age only.
