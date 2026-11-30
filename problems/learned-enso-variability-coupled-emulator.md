---
id: learned-enso-variability-coupled-emulator
title: A learned emulator of ENSO over a thousand years
short: A trained model of the El Niño and La Niña cycle that reproduces the variability of a long control run, over a thousand simulated years.
field: climate
tags:
- enso
- coupled emulator
- variability
- long runs
- climate model
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Studies of extreme El Niño and La Niña events could use thousands of years of emulated variability, instead of a few centuries of model output.
target:
- metric: Power spectrum of the Niño 3.4 index vs a 1000-year control run, held-out segment, ratio of power at 2 to 7 years
  goal: ≥ 0.8 and ≤ 1.25
- metric: Frequency of El Niño events with sea surface temperature anomaly of 2 K or more, vs the control run
  goal: within 20%
- metric: Drift in global mean surface temperature over 1000 emulated years
  goal: ≤ 0.1 K
- metric: Wall time for 1000 emulated years, one H100 GPU
  goal: ≤ 1 h
compute: A long reference control run, then GPU-days of training. Emulation of 1000 years takes an hour.
starting_points:
- name: ACE
  url: https://github.com/ai2cm/ace
  note: A learned climate emulator with long-run stability methods to build on.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The El Niño Southern Oscillation is a cycle of warm and cool phases in the tropical Pacific, every few years. It affects rainfall, droughts and floods across the globe. Its strength and timing are not fully known, and in a warming climate, its extremes are a major open question.

Long control runs of climate models can show the cycle's variability, but they are costly, and a few centuries of data give a limited sample of extremes. A learned emulator could give many more years, if it captures the right spectrum and the rare large events, and does not drift.

This problem asks for a coupled learned emulator that reproduces ENSO variability and its extreme events from a long control run, and stays stable for a thousand years.

## Why it matters

Forecasters and climate researchers want to know how often strong ENSO events will occur, and how that changes with warming. A thousand-year emulator would give a much better sample of the rare events than the model runs available today.

## The benchmark

Status: **needed**.

The reference is a 1000-year control run from a full coupled model, of which a held-out segment is kept back by the benchmark keepers. The emulator is trained on the earlier part, and is checked on the held-out segment and on a further run generated after the code is frozen. The harness compares the variability spectrum and extreme event frequency.

The harness reports the spectral ratio of the Niño 3.4 index, the frequency of strong events, the drift in global mean temperature over 1000 emulated years, and the wall time on one H100 GPU.

## What exists today

Learned coupled emulators for the atmosphere and ocean are an active area. Some have reproduced the mean state and seasonal cycle well. ENSO is harder, because its variability depends on slow ocean processes and rare events. Few emulators have been tested over a thousand years, against a long control run, on the extreme events.

## Where to start

Start with a simple two-component emulator for the sea surface and the atmosphere in the tropical Pacific. Check the Niño 3.4 spectrum on a held-out segment. Add the extreme event frequency as a test. Then extend to the full global domain, and run a long test to check drift. Keep the control run as the reference in every comparison.

## What counts

Meeting all four targets is a full solution. An emulator that matches the spectrum but produces too few strong events earns partial credit for the spectrum and speed targets.
