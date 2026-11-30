---
id: disk-instability-outburst-simulator
title: Laptop-scale simulator for X-ray binary outburst light curves
short: A fast model of the disk instability that makes X-ray binaries flare up and fade, tested against the light curves that telescopes have recorded.
field: astrophysics
tags:
- x-ray binaries
- disk instability
- light curves
- accretion
- time-dependent models
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Observers could predict the timing and brightness of the next outburst from the state of a binary, and population studies could compare many systems on equal terms.
target:
- metric: Mean absolute error in outburst onset time, in days, on held-out outbursts versus observed light curves
  goal: ≤ 3
- metric: Peak luminosity versus observed peaks in the same held-out set, mean log10 error
  goal: ≤ 0.2 dex
- metric: Time to simulate a 10-year light curve, one laptop CPU
  goal: ≤ 10 min
compute: Calibration is a few hundred model runs on a laptop or small CPU node. Public light curves are needed for the comparison.
starting_points:
- name: HEASARC (NASA High Energy Astrophysics Science Archive)
  url: https://heasarc.gsfc.nasa.gov
  note: A public archive of X-ray observations, a source of light curves for testing outburst models.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many black hole and neutron-star binaries flare up for weeks or months, then return to quiet. The flares are thought to come from a disk instability that changes how fast gas falls onto the compact object. The timing and brightness of the flare depend on the disk size, the mass supply, and how the disk heats up and cools down.

Time-dependent models of this instability exist, but their predictions are sensitive to assumptions about how the disk transports angular momentum. Calibrating them against observations is slow, and the models are rarely compared with the full set of outbursts that have been recorded.

The problem asks for a fast outburst simulator that reproduces observed light curves across many binaries. It must be tested on outbursts it was not calibrated on, and it must report honestly where it fails.

## Why it matters

X-ray astronomers use outburst models to plan observations and to judge which binaries are likely to flare. Theorists use them to test the physics of disk transport against data.

## The benchmark

Status: **needed**.

Reference light curves come from public X-ray archives for a set of binaries. The benchmark keepers hold back a set of outbursts, chosen after the simulator is frozen, that are not used in calibration. The harness reports the timing error, the peak error on that set, and the time for a 10-year simulation on the stated laptop CPU.

## What exists today

Time-dependent disk instability models reproduce many features of observed outbursts, including the rise and the decline. They depend on uncertain transport prescriptions and on the outer disk state, so predictions for individual systems can differ widely. Few models are tested on blind outbursts, and comparisons across many systems are rare.

## Where to start

Choose a disk model with a small number of transport parameters and calibrate them on a subset of outbursts from public archives. Test the model on outbursts that were not used. Use a simple scheme for the time evolution, and check that it converges. Report which outburst types the model fails on. Publish the code and the calibration.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a model that meets the timing line on a subset of binaries, and to a documented list of outburst types where the model fails.
