---
id: normalizing-flow-gw-posterior-sampler
title: Learned sampler that replaces slow nested sampling for single mergers
short: A trained model that draws the same range of masses and spins for a detected merger as the standard slow method, but in a fraction of the time.
field: astrophysics
tags:
- normalizing flows
- posterior sampling
- gravitational waves
- bayesian inference
- machine learning
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Analysts could get a full posterior for each new event in minutes, and could rerun the analysis with different waveform models for comparison.
target:
- metric: Overlap of the learned posterior with a reference posterior from nested sampling on a held-out set of events, Jensen-Shannon divergence averaged over mass and spin parameters
  goal: ≤ 0.02
- metric: Coverage of 90 % credible intervals on simulated events not used in training, fraction inside the interval
  goal: ≥ 85 %
- metric: Time to produce one posterior, one H100 GPU
  goal: ≤ 5 min
compute: Training needs a few million simulated signals and a day or two of GPU time. Reference posteriors come from a standard sampler and need a CPU cluster.
starting_points:
- name: dynesty
  url: https://github.com/joshspeagle/dynesty
  note: A nested sampler commonly used as the reference for gravitational-wave posteriors.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

After a merger is detected, the analysts want a posterior: a range of plausible masses, spins and distances. The standard way to get it is a sampler that explores the parameter space with many waveform evaluations. This can take hours to days for a single event.

A learned model can be trained to draw from the posterior directly, once it has seen many simulated signals with known parameters. Such a model is fast, but it is only useful if its posteriors match the reference and its credible intervals have the right coverage.

The problem asks for a learned sampler that produces posteriors for single mergers in minutes. It must match a reference sampler on held-out events and must give intervals with the stated coverage. It should flag events where it is not reliable.

## Why it matters

Observers need posteriors for each event in time to point telescopes at it. Theorists use the same posteriors to test population models, so accuracy matters as much as speed.

## The benchmark

Status: **needed**.

Reference posteriors come from nested sampling with a public library on a set of simulated events. The benchmark keepers hold back a set of simulated events, generated after the sampler is frozen, that were not used in training. The harness compares the learned and reference posteriors on those events, checks interval coverage, and times one posterior on the stated GPU.

## What exists today

Learned samplers for gravitational-wave posteriors exist in research prototypes and have been used on archived events. They are fast, but their agreement with reference samplers is usually shown on a small number of cases. Coverage on blind simulations is not always reported, and their behaviour on unusual events is hard to judge.

## Where to start

Generate a large set of simulated signals with known parameters, using a standard noise model. Train a conditional normalizing flow that maps detector data and a few summary features to the posterior. Compare with nested-sampling posteriors on a held-out set. Check coverage and add a flag for events where the flow's output is unstable. Test on archived events and publish the trained model with its test set.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a sampler that meets the overlap line for chirp mass alone, and to a documented flag that catches the events where coverage fails.
