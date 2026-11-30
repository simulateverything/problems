---
id: hail-size-diagnostic-model-output
title: A fast hail-size diagnostic for convective model output
short: A quick calculation that estimates hail size from model fields, so climate runs can count hail-prone storms.
field: climate
tags:
- hail
- severe storms
- diagnostics
- convection
- climate model output
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Climate and insurance studies could count hail-prone days in long runs, with a check against observed hail reports.
target:
- metric: Hail days vs severe-hail storm reports over held-out seasons, critical success index
  goal: ≥ 0.4
- metric: Hail size class vs radar-derived hail size, share of cases within one size class
  goal: ≥ 75%
- metric: Wall time for one decade of hourly output, one 64-core CPU node
  goal: ≤ 1 hour
compute: A laptop for development. Test decades take minutes on one CPU node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Hail forms when ice grows in strong updrafts inside thunderstorms. The stones can be large enough to damage crops, cars and roofs. Most climate models cannot resolve the updrafts that make hail, so hail is estimated from larger-scale fields instead. Common estimates use the instability of the air, the wind shear, and the height of the freezing level.

These diagnostics are crude. They can say that hail is likely, but not how large the stones will be. Observed hail reports are also biased. They are more common where people live, and they depend on who was watching.

This problem asks for a fast hail-size diagnostic, checked against reports and radar, that can run over long climate outputs and gives both occurrence and size.

## Why it matters

Insurers, agriculture groups and climate researchers want to know how often damaging hail will occur. A cheap diagnostic lets a long run give a hail climatology, not only a few case studies.

## The benchmark

Status: **needed**.

Reference data are severe weather storm reports, and radar-derived hail products where they exist. Test seasons are held out by the benchmark keepers, and the diagnostic is frozen before they are run. The reports are used with their known biases, so the harness also checks results in the best-observed regions separately.

The harness reports the critical success index for hail days, the size class agreement with radar, and wall time for a decade of hourly output on one 64-core CPU node.

## What exists today

Hail diagnostics that combine instability, wind shear and freezing level are used by forecast services and climate studies. They are simple and fast, but they are validated mostly against reports, which are biased. Diagnostics that also predict hail size, and that are calibrated across several regions and tested on seasons held out of calibration, are less common.

## Where to start

Start with a published-style diagnostic that combines instability and shear. Add the freezing level and a measure of updraft strength from the model's wind fields. Calibrate on a set of past seasons in one region, and test on the rest. Map the reports onto the model grid carefully, because report density varies. Then extend to size classes using radar data where it exists.

## What counts

Meeting all three targets is a full solution. A diagnostic that finds hail days but cannot give size earns partial credit for the occurrence and runtime targets.
