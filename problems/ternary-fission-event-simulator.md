---
id: ternary-fission-event-simulator
title: A simulator for ternary fission with three fragments
short: A model of the rare splitting of a nucleus into three pieces, giving the energies, masses and angles of each piece.
field: nuclear
tags:
- fission
- ternary-fission
- three-body
- simulation
- fragments
difficulty: 75
benchmark: needed
status: open
reviewed: false
unlocks: Radiation safety and detector teams could predict the light charged particles from ternary fission, which add to fuel and detector backgrounds.
target:
- metric: Ternary fission rate per fission event vs measured rates for 5 benchmark nuclei, relative error
  goal: ≤ 50 %
- metric: Mean energy of the light charged particle vs measured spectra for the same 5 nuclei, absolute error
  goal: ≤ 1 MeV
- metric: Angular distribution of the light particle vs measured values for the same nuclei, mean absolute error
  goal: ≤ 10 degrees
- metric: Sampling rate for complete ternary events, one 64-core CPU node
  goal: ≥ 10⁵ events per second
compute: Monte Carlo sampling of three-body configurations, each evaluated with a short classical trajectory. Modest CPU cost.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most fissions split a nucleus into two pieces. In a small fraction of events, a third light particle comes out as well, most often an alpha particle. This is called ternary fission. The light particle carries energy and shifts the momentum of the heavy pieces, so it matters for fuel behaviour and for the background in detectors. Models so far describe the average energy of the light particle well, but few predict how often it occurs for many nuclei, and the angles are often fitted by hand. The ask is an open simulator that gives rates, energies and angles from one physical model, tested on nuclei it was not tuned on.

## Why it matters

Reactor and radiation safety teams need the light charged particles from ternary fission, which add to backgrounds and fuel effects. On day one, a team generates ternary events for a shielding or detector response study.

## The benchmark

Status: **needed**.

Reference data are measured ternary fission rates, light particle energy spectra and angular distributions for a few actinides, from public experiments and evaluations. Five nuclei form a blind, held-out set kept by benchmark keepers. The harness compares rates, spectra and angles on that set. It times a fixed sample batch on 64 CPU cores.

## What exists today

Ternary fission has been modelled with classical trajectory and scission-based approaches, which reproduce the average light particle spectrum. Few models predict the rate for many nuclei. The angular distribution is often treated as a fitted input rather than a prediction.

## Where to start

Use a classical three-body model in which the light particle is emitted from the neck region at scission. Fit the emission point and energy on two nuclei, then test on three others. Keep the rate calculation separate, with its own parameters, so that it can be checked on its own. Vectorise the event sampling, and keep the random-number seed in each output file.

## What counts

Meeting the target means passing all four lines on the held-out nuclei. Partial credit goes to a simulator that reproduces the light particle energy spectrum for the held-out nuclei, even if the rate line is missed.
