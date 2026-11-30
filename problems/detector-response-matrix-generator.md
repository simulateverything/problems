---
id: detector-response-matrix-generator
title: A detector response matrix generator for gamma spectrometers
short: A tool that predicts the full pattern of signals a gamma spectrometer records for a source of known energy, used to unfold measured spectra.
field: nuclear
tags:
- detector-response
- gamma-spectroscopy
- response-matrix
- simulation
- unfolding
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Spectroscopy groups could build the response for a new detector in days, and unfold measured spectra with the same response model they used for calibration.
target:
- metric: Full-energy peak efficiency vs measured values for 12 benchmark sources and detector geometries, mean relative error
  goal: ≤ 3 %
- metric: Peak shape (low-energy tail) vs measured spectra for the same sources, mean absolute error in fraction of counts
  goal: ≤ 1 %
- metric: Wall time for a response matrix over 500 energies, one 64-core CPU node
  goal: ≤ 2 h
- metric: 'Licence: OSI-approved, builds from source'
  goal: pass
compute: Monte Carlo transport of photons through the detector for a grid of energies and positions. A few hours on a CPU node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A gamma spectrometer does not record each photon energy exactly. Photons can scatter out of the detector, leave part of their energy behind, or add to a background. The response matrix links the true photon energies to the recorded pattern, and it is used to unfold a measured spectrum. Building it needs a careful transport model of the detector and its shielding. Tools exist, but they are often tied to one detector design, and the response is not always checked against measured sources. The ask is an open generator that builds a response matrix for a detector geometry, checked against measured peaks and efficiencies.

## Why it matters

Nuclear safeguards, environmental and medical gamma groups use spectrometers to identify and quantify sources. On day one, a group builds the response for its detector, unfolds a measured spectrum, and reports activities for its samples.

## The benchmark

Status: **needed**.

Reference values are measured full-energy peak efficiencies and spectrum shapes for calibrated gamma sources in a range of detector geometries, from published calibration data. Twelve source and geometry combinations form a blind, held-out set kept by benchmark keepers, and the author does not see their measurements. The harness compares efficiencies and peak shapes on that set, and times the matrix on one 64-core CPU node.

## What exists today

Detector response tools are used by most gamma spectroscopy groups, usually in commercial or lab-specific form. Efficiency is often modelled well, and the low-energy tail and dead-layer effects are less consistent. Open generators with a documented test on several detectors are few.

## Where to start

Model a single detector with a simple geometry, and compare the full-energy efficiency at three energies with the measured values. Add the dead layer and the low-energy tail. Then extend to a second detector and to the blind sources.

## What counts

Meeting the target means passing all four lines on the blind sources. Partial credit goes to a generator that matches the full-energy efficiency within 5 % for one detector across its energy range.
