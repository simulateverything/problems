---
id: tornado-occurrence-from-convection-resolving-output
title: Predicting tornado occurrence from high-resolution model output
short: A model that estimates where tornadoes are likely, using convection-resolving simulations and checked against storm reports.
field: climate
tags:
- tornadoes
- severe storms
- convection-resolving
- probability
- calibration
difficulty: 85
benchmark: needed
status: open
reviewed: false
unlocks: Warning and research teams could see how tornado risk shifts across seasons and warming levels, with honest probabilities.
target:
- metric: Brier skill score for daily tornado probability vs held-out storm reports, against a climatology baseline
  goal: ≥ 0.2
- metric: Calibration error of predicted probabilities on held-out years
  goal: ≤ 0.05
- metric: Wall time per simulated year at 3 km, one H100 GPU, including the diagnostic
  goal: ≤ 1 day
compute: A library of convection-resolving runs, many GPU-days. Training takes a few GPU-days.
starting_points:
- name: WRF
  url: https://github.com/wrf-model/WRF
  note: A convection-resolving model that can produce the training runs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A tornado is a violent, narrow column of rotating air under a thunderstorm. It is one of the hardest severe weather events to predict. Tornadoes are small, short-lived and sensitive to fine details of the storm, and most storms that have the right ingredients produce none.

Convection-resolving models can produce storms that look like real ones, and some signals of tornado risk, such as rotation in the lowest kilometres, can be diagnosed from their output. Learning a probability from those signals is possible, but the events are rare, and the reports are uneven in space and time.

This problem asks for a tornado occurrence model, trained on convection-resolving output, that gives calibrated daily probabilities and beats a climatology baseline on years held out from training.

## Why it matters

Forecasters, emergency managers and researchers studying severe storm climate need tornado probabilities. A calibrated model based on physical signals would help them judge how risk changes with season and warming, and where the risk is poorly known.

## The benchmark

Status: **needed**.

The reference is tornado reports from the US Storm Prediction Center's public archive, held out by year. The training runs come from a convection-resolving model. The benchmark keepers hold back the most recent seasons, and these are added after the code is frozen. Scores are computed against a climatology baseline.

The harness reports the Brier skill score and the calibration error on held-out years, and the wall time per simulated year at 3 km on one H100 GPU.

## What exists today

Tornado forecasts exist for days ahead, and research models show some skill for severe weather in general. Predicting individual tornadoes from coarse or climate-scale output is not reliable. Storm reports are biased by population and by reporting practice, and few studies check calibration on held-out years.

## Where to start

Use a set of convection-resolving runs as inputs, with the storm reports as targets. Use the neighbourhood fields of updraft helicity and low-level shear, rather than single points. Train on early years, calibrate on a middle set, and test on the last years. Report calibration as well as skill, and compare with the climatology baseline.

## What counts

Meeting all three targets is a full solution. A model that beats climatology but is poorly calibrated earns partial credit for the skill and runtime targets.
