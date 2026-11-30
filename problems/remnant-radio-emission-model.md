---
id: remnant-radio-emission-model
title: Fast radio emission model for supernova remnants
short: A quick way to predict how bright a supernova remnant should be at radio wavelengths, from its size and age.
field: astrophysics
tags:
- radio-emission
- supernova-remnants
- synchrotron
- surveys
- magnetic-fields
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Radio surveys could be used to count and classify remnants across the Galaxy, because the expected brightness of each remnant would be known for its size and age.
target:
- metric: Surface brightness at 1 GHz vs measured values for 30 remnants with known distances, log error
  goal: ≤ 0.2 dex
- metric: Spectral index between 0.3 and 3 GHz vs measured indices, absolute error
  goal: ≤ 0.1
- metric: Time to compute the emission for one remnant, one laptop CPU
  goal: ≤ 1 s
compute: Laptop-scale computation. Calibration uses published radio data and takes a few CPU-hours.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Supernova remnants shine in radio light. Electrons spiral around magnetic fields that the shock has amplified, and they emit synchrotron radiation that gives a spectrum with a characteristic index. The brightness depends on the remnant's size, its age, the density of the gas it sweeps, and the fraction of energy that goes into electrons and fields. Those fractions are uncertain, and they are the main source of error when remnant brightness is used to find remnants or infer their ages. The task is to build an emission model that predicts surface brightness and spectral index from simple remnant properties, reproduces measured radio values for remnants with known distances, and runs fast enough to be used in population studies.

## Why it matters

Radio astronomers classify new remnants in survey images and check whether a faint shell is a remnant. A brightness model with calibrated errors makes these identifications more reliable and helps estimate the number of remnants in the Galaxy.

## The benchmark

Status: **needed**.

The reference is measured radio surface brightness and spectral indices of Galactic remnants with independently known distances, drawn from published radio surveys. Remnants used to fit the model are a separate subset, and the held-out remnants are chosen after the model is frozen. The harness reports the brightness and index errors on held-out remnants, and the time for one remnant on a laptop CPU.

## What exists today

Empirical surface brightness–diameter relations for remnants are widely used and carry errors of a factor of several. Physically based synchrotron models exist for individual remnants. A calibrated model across the Galactic population that reports its scatter has not been established.

## Where to start

Begin with the thirty best-measured remnants. Fit the electron and field fractions to match the 1 GHz brightness using their measured sizes and ages. Check the held-out brightness and the spectral index. Extend to the full sample only after the first set passes.

## What counts

Meeting the target means predicting brightness to within 0.2 dex and spectral index to within 0.1 on held-out remnants, with one remnant in a second on a laptop CPU. Partial credit goes to a brightness prediction that meets the target for young remnants only.
