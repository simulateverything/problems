---
id: automated-surface-observation-quality-control
title: Automated quality control for surface weather observations
short: An automatic filter that flags wrong or suspicious surface weather readings before they reach a forecast system.
field: climate
tags:
- quality control
- surface observations
- data assimilation
- outliers
- weather stations
difficulty: 18
benchmark: needed
status: open
reviewed: false
unlocks: Forecast systems could use more station data without a team of analysts checking each report by hand.
target:
- metric: Flagged readings that a trained analyst also flagged, on held-out stations and months, precision
  goal: ≥ 0.8
- metric: Good readings wrongly rejected, share of held-out readings
  goal: ≤ 0.5%
- metric: Wall time for one day of global station reports, one 64-core CPU node
  goal: ≤ 1 min
compute: A laptop for development. A year of data takes a few CPU-hours to check.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Weather stations report temperature, pressure, wind and humidity many times a day. Some readings are wrong. A sensor may be stuck, a station may have moved, or a report may have been typed in with a wrong unit. If these reach a forecast system, they can pull the model state away from the truth in the wrong direction.

Checks have been used for years. They include range limits, comparisons with nearby stations, and comparisons with the model's own short-term forecast. Each check is simple, but together they need careful tuning. Analysts still review many flagged reports by hand, which does not scale to large networks.

This problem asks for an automatic quality control method that flags bad readings with high precision, rarely rejects good ones, and runs on a full day of global station reports in minutes.

## Why it matters

Forecast centres run quality control before every assimilation cycle. Fewer bad readings means fewer errors in the analysis, and a clear rule set helps station networks find faulty instruments sooner.

## The benchmark

Status: **needed**.

The reference is a set of readings labelled by trained analysts as good or bad, from a public archive of past station reports. Stations and months are split, and a held-out period is kept back by the benchmark keepers and added after the code is frozen. Scores are computed against the analyst labels.

The harness reports the precision of flags, the share of good readings rejected, and the wall time for one day of global reports on one 64-core CPU node.

## What exists today

Operational centres use rule-based checks, comparisons with neighbours and with the model background, and a range of statistical tests. These are tuned by hand and fitted to each network. Learned classifiers for station quality control exist in research, but they are rarely tested across networks and periods they were not built on.

## Where to start

Start with the standard checks, and measure how each one performs against the analyst labels. Combine them with a simple classifier, such as a gradient-boosted tree, that uses the check values and the station's history. Hold out whole months and whole stations. Look at the errors by variable and region, since most problems sit in a few networks.

## What counts

Meeting all three targets is a full solution. A method that flags well but rejects too many good readings earns partial credit for the precision and runtime targets.
