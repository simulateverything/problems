---
id: low-latency-gw-sky-localisation
title: Low-latency sky localisation for gravitational-wave alerts
short: A fast method that estimates where in the sky a merger happened, within seconds of the detector data arriving, so telescopes can follow up quickly.
field: astrophysics
tags:
- sky localisation
- low latency
- gravitational waves
- alerts
- machine learning
difficulty: 22
benchmark: needed
status: open
reviewed: false
unlocks: Telescopes could point at the likely region of a merger within a minute of the alert, when the electromagnetic signal is still bright.
target:
- metric: Median angular error of the 90 % sky region on simulated events, compared with a full reference localisation
  goal: ≤ 10 % larger area than the reference
- metric: Fraction of simulated events whose true sky position lies inside the reported 90 % region, held-out set
  goal: ≥ 85 %
- metric: Time from data arrival to sky map, one 64-core CPU node
  goal: ≤ 30 s
compute: Training needs a set of simulated events and a few hours of CPU time. Running the alert pipeline needs a single node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A merger seen by a network of detectors can be located on the sky from the small differences in arrival time between the sites. Full localisation runs take minutes to hours, and the telescopes that search for the light from the merger need a sky map within seconds to minutes.

Fast approximations exist, but they can produce sky maps that are too small, which means the true position is missed. Learned models can be fast, but they must be tested on blind events to show that their regions contain the true position as often as stated.

The problem asks for a low-latency method that produces a sky map from the first seconds of detector data. Its 90 % regions must contain the true position at the stated rate, and it must not be much larger than the reference.

## Why it matters

Astronomers searching for the light from a merger need the sky region within minutes. A map that is too small can miss the host, and one that is too large wastes telescope time.

## The benchmark

Status: **needed**.

Reference localisations come from a full Bayesian sky-map calculation with a public library on simulated events. A set of simulated events, generated after the method is frozen, is held back by the benchmark keepers. The harness reports the area ratio and the coverage on that set, and times the pipeline on the stated CPU node.

## What exists today

Low-latency pipelines already produce sky maps within seconds to minutes, and they are used for real-time alerts. Their coverage is good for typical events, but the accuracy for unusual events and for poorly localised ones varies. Learned approaches exist in research, and few have been tested on blind simulated events with coverage reported.

## Where to start

Simulate events with the detector network's noise and sensitivity, and compute reference sky maps with a full calculation. Train a fast model that predicts the sky map from the first seconds of data. Check the coverage and the area ratio on a held-back set of events. Add a calibration step that widens the region where the coverage is low. Measure the latency on the stated CPU node and publish the pipeline.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a pipeline that meets the coverage line for well-localised events, and to a documented latency result.
