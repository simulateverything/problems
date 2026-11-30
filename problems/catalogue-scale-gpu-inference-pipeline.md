---
id: catalogue-scale-gpu-inference-pipeline
title: Full-waveform Bayesian pipeline for a whole catalogue in a day
short: A single pipeline that analyses dozens of mergers with full waveform models on one graphics card node, matching the slow reference results.
field: astrophysics
tags:
- bayesian inference
- catalogue
- gpu
- full waveforms
- gravitational waves
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Each data release could be analysed consistently with the best waveform models in a day, so that results from different events can be compared directly.
target:
- metric: Agreement of posterior medians for chirp mass and effective spin with the reference analysis on blind injected events, mean absolute difference in units of the posterior width
  goal: ≤ 0.2
- metric: Coverage of 90 % credible intervals on blind injected events, fraction inside the interval
  goal: ≥ 85 %
- metric: Wall time for 100 events with the full waveform model, one 8-GPU node
  goal: ≤ 24 hours
compute: A full run on a catalogue needs a GPU node for a day. Validation needs reference analyses on a CPU cluster for a set of blind events.
starting_points:
- name: bilby
  url: https://github.com/bilby-dev/bilby
  note: An open inference library whose reference analyses can be used for comparison.
- name: GWOSC (Gravitational-Wave Open Science Center)
  url: https://gwosc.org
  note: A public archive of detector data for testing the pipeline on archived events.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Analysing one merger with the best waveform models takes days on a cluster. A catalogue holds dozens or hundreds of mergers, and analysing them one at a time with the full models is too slow to repeat when the models improve. As a result, many catalogues use simpler models, and comparisons between them are hard to make.

Speeding up the pieces of the analysis, such as the waveform and the likelihood, is only part of the answer. The whole chain must fit on a small number of graphics cards, must handle precession and higher-order modes, and must give posteriors that match the reference.

The problem asks for an end-to-end pipeline that analyses a catalogue of events with full waveform models in about a day on one GPU node. Its results must match a reference analysis on blind injected events, and its credible intervals must have the stated coverage.

## Why it matters

Catalogue teams need consistent results across all events in a release. Theorists use the same results to test population models and general relativity, so the pipeline must be trusted as well as fast.

## The benchmark

Status: **needed**.

Reference posteriors come from slow, established analyses with a public library on a set of blind injected events. The benchmark keepers hold back the events, injected with parameters chosen after the pipeline is frozen. The harness compares posterior medians with the reference in units of the posterior width, reports coverage, and times the run on the stated GPU node.

## What exists today

Full-waveform analyses of individual events take hours to days on clusters, and catalogue releases have used simplified models or subsets of events for this reason. Faster methods for parts of the chain exist, but a complete, tested pipeline that runs a whole catalogue with full waveforms in a day is not established.

## Where to start

Profile a full analysis and move the most expensive parts, the waveform and the likelihood, to the GPU in batches over events. Use a sampler that can run many chains in parallel. Test the pipeline on blind injected events and compare with the reference posteriors. Measure coverage and add a calibration step if needed. Document each approximation, publish the code and test results, and check the timing on the stated node.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a pipeline that meets the agreement line for a subset of events, and to a timing result for a smaller catalogue on the stated node.
