---
id: gpu-relative-binning-likelihood
title: GPU relative-binning likelihood for gravitational-wave parameter estimation
short: A faster way to compare a detector signal with a waveform model, so that the core step of parameter estimation runs in a fraction of the time.
field: astrophysics
tags:
- relative binning
- likelihood
- parameter estimation
- gpu
- gravitational waves
difficulty: 24
benchmark: needed
status: open
reviewed: false
unlocks: Full Bayesian analyses of each detected merger could finish in minutes on one GPU, so rapid follow-up of new events becomes practical.
target:
- metric: Difference in log-likelihood versus the exact likelihood over a set of posterior samples for the test events, maximum absolute value
  goal: ≤ 0.1
- metric: Wall time for one likelihood evaluation over a full detector band, one H100 GPU
  goal: ≤ 0.5 ms
- metric: Wall time for a full parameter estimation of one binary black hole event, one H100 GPU
  goal: ≤ 30 min
compute: Validation needs exact likelihood runs on a CPU cluster for a set of test events. The GPU code itself is light.
starting_points:
- name: bilby
  url: https://github.com/bilby-dev/bilby
  note: An open Bayesian inference library for gravitational waves that can serve as the reference likelihood.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Parameter estimation for a gravitational-wave merger compares the detector data with a waveform model for many parameter choices. Each comparison sums over tens of thousands of frequency points. Most of the cost comes from repeating this sum for a waveform that changes only slightly between nearby parameter choices.

Relative binning reduces the cost by summing over a small number of frequency bins, and by reusing a reference waveform. It is an approximation, and it must be accurate enough that the posterior is not biased. Current implementations run on CPUs and are not tuned for the newest graphics cards.

The problem asks for a GPU version of the likelihood that matches the exact likelihood to a stated tolerance, for the full range of events in a catalogue. The result must not bias the inferred masses or spins.

## Why it matters

Analysts who must report results for a new merger within hours depend on this step. A faster likelihood lets them run more analyses, including checks with different waveform models.

## The benchmark

Status: **needed**.

Reference likelihoods come from the exact calculation in a public inference library on a set of simulated and archived events, with posterior samples drawn from that reference. The benchmark keepers hold back a set of events, chosen after the code is frozen, to test the tolerance. The harness reports the largest log-likelihood difference over the posterior samples, and the timings on the stated GPU.

## What exists today

Relative binning is used in several low-latency and full analyses and has been shown to give accurate posteriors for well-behaved events. Its accuracy degrades for signals with high spin or long duration unless the bins are chosen with care. Current code is mostly CPU-based, and GPU implementations exist only in research prototypes.

## Where to start

Implement the relative-binning likelihood on the GPU with batched waveform evaluation. Choose the frequency bins with a rule that depends on the event, and check the bias against the exact likelihood on held-back events. Run a sampler on a set of archived events and compare the posteriors with the reference. Profile the code and remove any step that does not scale. Publish the code with its tolerance tests.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a likelihood that meets the tolerance line for low-spin events, and to a timing result on the stated GPU.
