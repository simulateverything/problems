---
id: metallic-glass-crystallization-time-model
title: Crystallization time model for metallic glasses
short: A model that predicts how long a metallic glass can be held at a given temperature before it starts to crystallise.
field: materials
tags:
- metallic-glass
- crystallization
- kinetics
- heat-treatment
- alloys
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Process engineers could set the time and temperature for forming a metallic glass part, knowing how much margin there is before it crystallises.
target:
- metric: Time to the start of crystallisation at a given temperature, against measured values for held-out alloys from published studies
  goal: Within a factor of 2
- metric: Temperature range over which crystallisation is predicted to start, against measured onset temperatures for held-out alloys
  goal: Error ≤ 10 K
- metric: Time to predict a full time-temperature curve for one alloy, one laptop CPU
  goal: ≤ 1 minute
compute: A laptop for predictions. Calibration uses published calorimetry data, which is a small CPU job.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A metallic glass is strong and elastic, but it is stable only until it starts to crystallise. When it is heated during forming or joining, the crystals grow and the glass loses its properties. Engineers need to know how long a part can be held at a given temperature before the change starts.

Kinetic models of nucleation and growth, such as those based on classical nucleation theory, describe this time. The inputs, such as the interfacial energy and the diffusion rate, are hard to measure, and the models are usually fitted to one alloy. Differential scanning calorimetry gives a useful measure of the onset, but it is done at fixed heating rates.

The ask is a crystallisation model for metallic glasses, which takes an alloy and a temperature history, returns the onset time and temperature, and is tested on held-out alloys against measured onset data.

## Why it matters

Designers of metallic glass parts and welding and forming engineers would use it on day one. They would set a time and temperature, read the margin before crystallisation, and decide whether the process is safe.

## The benchmark

Status: **needed**.

Reference data are measured onset times and temperatures from published calorimetry studies of metallic glasses, with heating rates recorded. The benchmark keepers hold back a held-out set of alloys that is not released. The harness reports the timing error and the onset temperature error on the held-out set, and times one curve on a laptop CPU.

## What exists today

Classical nucleation and growth models describe the crystallisation of metallic glasses, and they are used in many papers. Their inputs are often fitted to a single alloy, and they can fail when the heating rate or the composition changes. Few open tools predict the time-temperature curve for many alloys, and fewer are tested on held-out alloys.

## Where to start

Take published calorimetry data for one metallic glass at several heating rates, and fit a classical nucleation and growth model. Check that it reproduces the onset at each rate. Then fit a simple composition-based rule for the parameters, and test on held-out alloys. Report the timing error and the onset temperature error separately, and state the range where the model is reliable.

## What counts

Meeting the target needs the timing error, the onset temperature error and the prediction time together. Partial results are a model that reproduces the onset at several heating rates for one alloy, and a held-out prediction within a factor of 2 for one alloy family.
