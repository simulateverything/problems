---
id: hierarchical-population-selection-effects
title: Fast selection-effect calculation for merger population inference
short: A quick and accurate method for correcting population results for the fact that loud mergers are easier to detect than quiet ones.
field: astrophysics
tags:
- population inference
- selection effects
- gravitational waves
- hierarchical bayes
- statistics
difficulty: 46
benchmark: needed
status: open
reviewed: false
unlocks: Population studies could be rerun for each new catalogue release in hours, with selection effects included consistently, so that the mass distribution of merging black holes can be tracked as detectors improve.
target:
- metric: Relative error in the detection efficiency versus a brute-force injection campaign, over a held-out set of population models
  goal: ≤ 5 %
- metric: Recovery of the injected mass distribution parameters in a blind injection challenge, bias in the power-law slope
  goal: ≤ 0.1
- metric: Wall time for a full hierarchical analysis with 10⁵ posterior samples per event, one 64-core CPU node
  goal: ≤ 6 hours
compute: Injection campaigns for validation need a large set of simulated detections, which is a CPU-cluster job of a day or two. The analysis itself runs on one node.
starting_points:
- name: GWOSC (Gravitational-Wave Open Science Center)
  url: https://gwosc.org
  note: A public archive of detector data and catalogue results, used to check the inferred population against real events.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Detectors see mergers that are loud enough to pass a threshold, so the set of detected events is not a fair sample of all mergers. Heavier black holes, for example, are seen out to larger distances. Population studies must correct for this, and the correction, called the selection function, depends on the population model being tested.

The standard approach is to simulate many injected signals and count how many are detected. This is accurate but expensive, and it must be repeated for each model tested. Shortcuts exist, but they can bias the result when the model is far from the data.

The problem asks for a fast, accurate way to compute the selection function over a wide range of population models. It must match a brute-force injection campaign and must recover injected population parameters in a blind test.

## Why it matters

Astronomers use population results to say how common different black hole and neutron star mergers are, and how their masses change over cosmic time. Accurate selection effects are needed for any such claim.

## The benchmark

Status: **needed**.

Reference detection efficiencies come from a brute-force injection campaign with a public detection pipeline on a set of population models. The benchmark keepers hold back a set of population models, chosen after the method is frozen, for the efficiency check. A blind injection challenge with synthetic events and a population the method has not seen is run by the keepers. The harness reports the efficiency error, the recovered slope bias, and the runtime on the stated CPU node.

## What exists today

Several analyses use injection campaigns with large sets of simulated signals to estimate the selection function. Some use interpolation or reweighting across population models to avoid repeating the campaign. These shortcuts work well near the population used to build them, and their accuracy far from it is harder to judge. Results from different groups can differ because of these choices.

## Where to start

Run an injection campaign over a broad range of masses, spins and distances with a standard detection pipeline. Build an interpolation of the detection efficiency that depends on the population parameters, and check it on held-back population models. Add a correction where the interpolation is least accurate. Run the hierarchical analysis on archived events and on a blind injection set. Publish the efficiency table and the code.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to an efficiency method that meets the accuracy line for one family of population models, and to a validated blind-injection result that recovers the slope within the bias line.
