---
id: learned-ensemble-heatwave-spread-emulator
title: A learned emulator of heatwave spread across a climate ensemble
short: A trained model that reproduces the full range of heatwave outcomes in a large climate ensemble, from a few members of a model.
field: climate
tags:
- heatwaves
- ensemble
- climate emulator
- extremes
- machine learning
difficulty: 80
benchmark: needed
status: open
reviewed: false
unlocks: Heat risk studies could run many more heatwave scenarios per region, with the spread of a large ensemble, at a small cost.
target:
- metric: Annual maximum of 3-day mean temperature at held-out members, 1-in-50-year level, relative error vs the full ensemble
  goal: ≤ 10%
- metric: Spread of heatwave duration across members, ratio to the full ensemble spread
  goal: ≥ 0.9 and ≤ 1.1
- metric: Time to generate 1000 emulated years for one region, one 64-core CPU node
  goal: ≤ 10 min
compute: A large archived ensemble for training, GPU-days. Generation of many years is fast.
starting_points:
- name: CMIP6
  url: https://pcmdi.llnl.gov/CMIP6/
  note: The archive of climate model ensembles, the source of training data for heat extremes.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Heatwaves are becoming more common and more intense. Their risk depends on rare outcomes, and a single model run gives only a few examples of a 1-in-50-year event. Large ensembles give more examples, but they are costly, and few groups can run them for many scenarios.

A learned emulator can produce many more years of heat, if it reproduces the spread across the ensemble, not only the average. The spread includes the duration and timing of heatwaves, and it is these features that set the health and energy impacts.

This problem asks for a learned emulator that reproduces the spread of heatwave outcomes in a large ensemble, including rare long events, and is tested on ensemble members it was not trained on.

## Why it matters

Public health and energy planners need the odds of extreme heat, not only its average. An emulator that reproduces the ensemble spread would let them test how the risk changes, and quantify the uncertainty in each estimate.

## The benchmark

Status: **needed**.

The reference is a large archived climate ensemble, with held-out members and a held-out warming level kept back by the benchmark keepers. Heat extremes are computed from daily temperature for each member. The emulator is trained on the other members, and the spread and the rare-event levels are compared with the held-out ensemble.

The harness reports the error in the 1-in-50-year heat level, the spread ratio of heatwave duration, and the time to generate 1000 years for one region on one 64-core CPU node.

## What exists today

Large model ensembles show the range of heat outcomes, and statistical methods estimate rare levels from them. Learned emulators of daily temperature are being developed, and some capture the average heat well. Few reproduce the spread of heatwave duration across members, and fewer are tested on held-out members and warming levels for the rare extremes.

## Where to start

Begin with a model of daily temperature anomalies for one region, fitted to a small set of members. Add the heatwave duration as a test. Check the spread across held-out members. Then extend to more regions and warming levels. Compare with a fitted extreme value model on the same members as the baseline.

## What counts

Meeting all three targets is a full solution. An emulator that matches the rare heat levels but collapses the spread of duration earns partial credit for the first and third targets.
