---
id: fission-gamma-cascade-generator
title: A gamma-ray cascade generator for fission fragments
short: A tool that simulates the gamma rays a fission fragment emits as it cools down, for detector and reactor studies.
field: nuclear
tags:
- fission
- gamma-rays
- cascade
- monte-carlo
- detectors
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Detector and reactor groups could generate realistic prompt gamma sources for each fission event, rather than fitted average spectra.
target:
- metric: Total prompt gamma multiplicity per fission vs measured values for 10 benchmark fissioning systems, absolute error
  goal: ≤ 0.5 photons
- metric: Mean gamma energy vs measured spectra for the same 10 systems, absolute error
  goal: ≤ 0.1 MeV
- metric: Total gamma energy per fission vs measured values for the same systems, relative error
  goal: ≤ 5 %
- metric: Sampling rate for complete fission events with gamma cascades, one 64-core CPU node
  goal: ≥ 10⁴ events per second
compute: Per event, a cascade of tens of gamma emissions per fragment, sampled from level schemes and statistical level densities. Modest CPU cost, no GPU needed.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When a fission fragment is born, it is hot and spinning. It cools by emitting a cascade of gamma rays, each carrying a little energy, until it reaches its lowest state. The cascade shapes the gamma spectrum that detectors see, and it adds to the heat in a reactor core. Models of this cascade use level schemes where they are known, and statistical level densities where they are not. The ask is an open generator that produces whole cascades for each fragment, consistent with the total gamma energy and the measured spectra, and fast enough to run inside detector simulations.

## Why it matters

Detector designers and reactor safety analysts need the gamma sources that fission produces. On day one, a detector team samples fission events from this generator and feeds the gamma rays into a detector model for a calibration or background study.

## The benchmark

Status: **needed**.

Reference data are measured prompt gamma multiplicities, mean energies and total energies for thermal and fast fission, from public evaluations and open literature. Ten systems are held back by benchmark keepers, and the author does not see them. The harness compares mean multiplicity, mean energy and total energy on the held-out set. It times a fixed event batch on 64 CPU cores.

## What exists today

Statistical gamma cascade models are used in several fission codes, and they describe the average gamma spectrum for common systems. Level schemes are incomplete for many neutron-rich fragments. Spin distributions are often assumed rather than tested against data.

## Where to start

Use a standard statistical cascade model with level densities from a published set. Start with one fragment and check the cascade energy against the known excitation energy. Then add a spin distribution, tested on a few systems where spin data exist. Sum over fragments for each event and check the total gamma energy first. Use a random-number seed for each event so runs can be repeated.

## What counts

Meeting the target means passing all four lines on the held-out systems. Partial credit goes to a generator that passes the total energy line and the sampling speed line, even if the multiplicity line is missed.
