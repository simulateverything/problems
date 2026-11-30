---
id: supernova-neutrino-signal-predictor
title: Predictor for neutrino detector signals from supernova simulations
short: A tool that turns a supernova simulation into the number and energy of neutrinos a detector on Earth would record.
field: astrophysics
tags:
- neutrino-signal
- supernovae
- detectors
- simulation-output
- forward-modelling
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Observers preparing for a nearby supernova could compare their detector data with a set of models within minutes of the event.
target:
- metric: Event count per time bin for a water Cherenkov detector, vs a full detector simulation of the same model
  goal: ≤ 5% error
- metric: Mean event energy per time bin, vs the same full detector simulation
  goal: ≤ 3%
- metric: Time to compute the signal for one model over 10 s, one laptop CPU
  goal: ≤ 10 s
compute: A laptop or small node is enough. Validation needs a few CPU-days of full detector simulations.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A supernova in our galaxy would send a burst of neutrinos through Earth, and a handful of large detectors would record them. The number and energy of the recorded events depend on the neutrino fluxes from the explosion and on how each detector responds. Forward modelling turns a simulation's neutrino output into a predicted detector signal, and this must be fast, because an event may be followed by a live alert and a limited time to compare models. Full detector simulations are slow. The task is to build a predictor that reproduces a full detector simulation for common detector types, using a short list of response functions, and that runs within seconds on a laptop.

## Why it matters

Teams monitoring for a galactic supernova want to know quickly which explosion model fits the first events. A fast predictor lets them compare models in real time, which helps the community respond to the event.

## The benchmark

Status: **needed**.

The reference is a full detector simulation, including detector response and background, applied to a set of supernova neutrino spectra from published simulations. Models not used in building the response functions are chosen after the predictor is frozen. The harness reports event count and mean energy errors per time bin against the full simulation, and the time for one model on one laptop CPU.

## What exists today

Forward modelling codes for supernova neutrino signals exist for several detector types. They are accurate but built around full simulations and not designed for live comparison. Simple analytic approximations for event rates are used in alert systems and are checked only in limited cases.

## Where to start

Begin with a single water Cherenkov detector and a single supernova model. Compare the event count per time bin with a full simulation and fit a short list of response factors. Extend to the mean event energy, then to a second model and a second detector type.

## What counts

Meeting the target means event counts within 5% and mean energies within 3% per time bin against the full simulation, computed in ten seconds on a laptop. Partial credit goes to a predictor that meets the count target for one detector type.
