---
id: end-to-end-jet-surrogate-reconstructed
title: End-to-end surrogate from parton jets to reconstructed jets and MET
short: A learned model that maps parton-level jets to the reconstructed jets and missing transverse energy a detector would record.
field: particle
tags:
- fast-simulation
- jets
- missing-energy
- detector-response
- surrogate
difficulty: 78
benchmark: needed
status: open
reviewed: false
unlocks: Studies of jet energy scale and missing energy in many scenarios could run on fast reconstructed samples, which speeds up detector design and analysis optimization.
target:
- metric: Jet energy response and resolution against the full simulation and reconstruction, for jets from 50 to 1000 GeV, relative difference in the mean response
  goal: ≤ 1%
- metric: Missing transverse energy distribution in events with two jets against the full simulation, χ² per bin over 30 bins
  goal: ≤ 1.2× full simulation
- metric: Time per event on one H100 GPU, against the full simulation and reconstruction on one 64-core CPU node
  goal: ≤ 0.001× full simulation time
compute: Training needs a large full-simulation sample with reconstruction, which is the main cost. Sampling is cheap.
starting_points:
- name: Delphes
  url: https://cp3.irmp.ucl.ac.be/projects/delphes
  note: Fast parametrized detector simulation, useful as a simpler baseline.
- name: Geant4
  url: https://geant4.org
  note: Toolkit behind the full detector simulation used as the reference.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A real detector does not record a parton. It records a set of energy deposits, which are clustered into jets, and it misses the energy carried away by neutrinos and other invisible particles. The response of the detector, meaning how much energy is lost or mismeasured, depends on the particle type, on the jet energy and on the detector's materials and calibration. Full simulation and reconstruction of this response is one of the most expensive steps in an experiment.

Fast parametrized simulations are cheap, but they do not capture the correlations between the jets and the missing energy, which matter for searches with large missing energy. A learned surrogate could capture these correlations if it is trained on full simulation and reconstruction.

The ask is a surrogate that maps parton-level jets to reconstructed jets and missing transverse energy, reproduces the full response and resolution, and runs at the stated fraction of the full cost.

## Why it matters

Searches for new particles that escape the detector rely on the missing energy distribution, and jet energy scale uncertainties drive many precision measurements. A fast, faithful surrogate would let analysts test these effects with much larger samples.

## The benchmark

Status: **needed**.

The reference is a full simulation and reconstruction of a published detector geometry, for jets and events with missing energy at a stated energy. The held-out part is a set of events from a different process not used in training, generated after the surrogate is frozen. The harness compares the jet response and resolution, the missing energy distribution and the timing, using one H100 GPU for the surrogate and one 64-core CPU node for the full chain.

## What exists today

Parametrized fast simulations are used widely, and they reproduce the average jet response well. Full simulation is the reference for resolution tails and correlations. Learned surrogates for calorimeter response and for missing energy have been studied, and they show promise. Reproducing the full correlations and tails across processes is an open problem.

## Where to start

Take a published full simulation of a simple detector, and train a surrogate for the jet response as a function of jet energy and angle. Compare the mean response and resolution with the reference. Add the missing energy for two-jet events, and check the distribution. Then extend to a second process as the held-out case.

## What counts

The surrogate meets the target when the jet response, resolution and missing energy distribution match the held-out full simulation within the stated limits, at the stated speed. Partial credit goes to a correct jet response for one detector geometry, and to a missing energy distribution that matches for two-jet events.
