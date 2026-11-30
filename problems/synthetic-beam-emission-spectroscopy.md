---
id: synthetic-beam-emission-spectroscopy
title: Synthetic spectra for neutral-beam diagnostics
short: An open code that turns a simulated plasma and beam into the light spectra that neutral-beam diagnostics measure, for a fair comparison with data.
field: plasma
tags:
- synthetic diagnostic
- spectroscopy
- neutral beam
- charge exchange
- fast ions
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Models of ion temperature, rotation and fast ions could be checked against the same spectra the instruments record.
target:
- metric: Line intensity and Doppler width vs a detailed collisional-radiative reference, benchmark beam and plasma cases
  goal: Within 5%
- metric: Spectrum at one view vs published measured spectra, published discharges
  goal: Within 10% of measured
- metric: Wall time for one view with 10⁵ beam-plasma samples, one 8-core CPU node
  goal: ≤ 5 min
compute: A single view samples many beam and plasma points, so runs take minutes on a small node. Full discharge comparisons need a cluster.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Neutral-beam diagnostics fire a beam of atoms into the plasma. Fast ions and impurities exchange electrons with the beam, and the light they emit is recorded by spectrometers. The width and shift of the spectral lines give the ion temperature and rotation, and the intensity gives the density of the emitting ions.

To use the data, a model has to produce the same light, including the beam attenuation, the excited states and the viewing geometry. Those calculations are detailed and often specific to one machine. Without them, a comparison with a simulation can be off by a large factor.

This problem asks for an open synthetic spectrum code for neutral-beam emission. It must match a detailed reference on benchmark cases and published measured spectra, and it must run one view in a few minutes on a small node.

## Why it matters

Transport and profile teams compare their ion temperatures and rotation with beam spectroscopy every shot. On day one, a team would run the code on a simulated discharge and check the predicted spectrum against the measured one for the same view.

## The benchmark

Status: **needed**.

Reference data are line intensities and widths from a detailed collisional-radiative calculation on benchmark beam and plasma cases, and spectra from published discharges. A held-out set of beam and plasma cases is generated with a fixed seed after the code is frozen, and each one is checked against the detailed reference. Measured spectra are used only as a final check.

The harness reports intensity and width error and wall time on one 8-core CPU node.

## What exists today

Synthetic beam-emission codes exist in several laboratories and are used for profile analysis, and open versions are available for some machines. Full treatments of excited states and fast-ion effects are detailed and not always shared. Honest status: the physics is known, but an open code that covers the full spectrum and is checked against measured data is not standard.

## Where to start

Start with the beam attenuation and the charge-exchange rates for a simple beam in a uniform plasma, and check the emitted intensity against the detailed reference. Add the Doppler broadening and the viewing geometry, then test on the published discharges. Report how the spectrum changes with the excited-state population.

## What counts

A code that meets the intensity and width targets on held-out cases, and runs one view in five minutes on one node, meets the goal. Partial credit goes to a code that matches the reference for one beam energy and one view only.
