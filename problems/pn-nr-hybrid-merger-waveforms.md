---
id: pn-nr-hybrid-merger-waveforms
title: Hybrid waveform joining analytic inspiral to simulated merger
short: A waveform model that joins the slow spiral phase, described by analytic theory, to the final plunge and ringdown, taken from supercomputer simulations.
field: astrophysics
tags:
- hybrid waveforms
- post-newtonian
- numerical relativity
- merger
- gravitational waves
difficulty: 74
benchmark: needed
status: open
reviewed: false
unlocks: Detector analyses would have one accurate description of the whole signal, from the first seconds to the ringdown, which removes a major source of bias in mass and spin estimates for heavy mergers.
target:
- metric: Mismatch against held-out numerical relativity waveforms for total mass above 50 solar masses, worst case over the held-out set
  goal: ≤ 1 %
- metric: Mismatch against held-out numerical relativity waveforms for precessing systems, mean over the held-out set
  goal: ≤ 2 %
- metric: Time to evaluate one waveform, one 64-core CPU node
  goal: ≤ 100 ms
compute: Calibration needs a large set of numerical relativity runs, which is the main cost. Fitting and testing take a few CPU-days.
starting_points:
- name: SXS Collaboration catalogue
  url: https://www.black-holes.org
  note: A public catalogue of numerical relativity runs used for calibration and testing.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The signal from two merging black holes has three stages. The slow spiral is described well by analytic theory, which is called the post-Newtonian expansion. The final plunge and the ringdown, when the merged hole rings down to rest, can only be modelled accurately by numerical relativity. Joining the two is the hard part.

Before the join, analytic theory drifts from the simulations, and after it, simulations are too few to cover all masses and spins. A bad join leaves a fingerprint that biases the masses and spins found in the data, especially for heavy and spinning systems.

The problem asks for a waveform model that joins analytic inspiral to simulated merger smoothly across the full parameter space. It must match held-out simulations at high mass and for spins that are not aligned with the orbit.

## Why it matters

Gravitational-wave analysts use these waveforms to measure the masses and spins of the heaviest mergers, and to test general relativity. Biases from a poor join can change those conclusions.

## The benchmark

Status: **needed**.

Reference waveforms come from numerical relativity runs in public catalogues. The benchmark keepers hold back a set of runs, including high-mass and precessing cases, that are chosen after the model is frozen and not used for calibration. Mismatch is computed over the detector band with the standard noise curve. The harness also times one evaluation on the stated CPU node.

## What exists today

Several hybrid and phenomenological waveform models are used in detector analyses. They match numerical relativity well for aligned spins and moderate masses. Their accuracy is lower for precessing systems and for very heavy systems, where there are few simulations, and different models can disagree by amounts that matter for heavy events.

## Where to start

Collect the numerical relativity runs and split them into calibration and held-out sets, with extra attention to high mass and precessing cases. Build the analytic inspiral to the highest order that is reliable, and match it to the simulations over a window before merger. Fit a smooth model of the merger and ringdown that depends on masses and spins. Check the mismatch on held-out runs and report where it is largest. Publish the model in a standard format with its tests.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a model that meets the high-mass line for aligned spins, and to a documented map of the mismatch for precessing systems.
