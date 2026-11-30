---
id: online-observation-error-estimation
title: Online estimation of observation error in an assimilation system
short: A method that learns how accurate each observation type is while the system runs, instead of relying on fixed error values set in advance.
field: climate
tags:
- observation error
- adaptive estimation
- data assimilation
- innovation statistics
- uncertainty
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Assimilation systems could adjust to a new instrument or a model change within days, without a long manual retune.
target:
- metric: Estimated error variance vs the true error on held-out observation types, ratio to the reference estimate
  goal: ≥ 0.8 and ≤ 1.2
- metric: Analysis RMSE at held-out radiosondes, vs the fixed-error baseline
  goal: ≥ 3% lower
- metric: Extra time per cycle vs the baseline, one 64-core CPU node
  goal: ≤ 5% extra
compute: A few CPU-hours per simulated month. Testing needs a complete assimilation system.
starting_points:
- name: DART
  url: https://github.com/NCAR/DART
  note: An open ensemble assimilation system, where such a method can be tested.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

An assimilation system must know how much to trust each observation. It uses an assumed error for each instrument and channel. If the assumed error is too small, the system pulls the state too hard towards noisy data. If it is too large, useful data is wasted.

These errors are normally set by hand, from past studies. They change when instruments are upgraded, when the model changes, or when the atmosphere is in an unusual state. The difference between an observation and the model's forecast, called the innovation, carries information about these errors, and can be used to estimate them.

This problem asks for a method that estimates observation errors from the innovations as the system runs, and improves the analysis compared with fixed values, on observation types and periods held out from the estimation.

## Why it matters

Errors in observation weights affect every forecast. Centres and research groups adjust them often. An automatic method would keep the weights right, and show when an instrument has changed.

## The benchmark

Status: **needed**.

The reference estimate of each observation error comes from a long, carefully checked tuning run. Observation types and months are held out by the benchmark keepers, and not used in estimation. The method is run on the same observations as the baseline with fixed errors, and the analyses are scored against held-out radiosondes.

The harness reports the ratio of estimated to reference error variance, the analysis RMSE compared with the fixed-error baseline, and the extra time per cycle on one 64-core CPU node.

## What exists today

Operational centres estimate observation errors by tuning and by periodic statistical studies, using innovations and background errors. Adaptive methods that adjust the errors on each cycle exist in research, and some have been tried in operational-style systems. Few are tested on held-out observation types or periods, and their robustness to sudden changes in instruments is less clear.

## Where to start

Start with a single observation type, such as one satellite channel. Compute the innovation statistics over a sliding window, and fit the error variance with a simple filter. Compare with the fixed value. Then add more types, and check the estimates on held-out types. Watch for feedback between the estimated errors and the analysis.

## What counts

Meeting all three targets is a full solution. A method that tracks the errors but worsens the analysis earns partial credit for the estimation target.
