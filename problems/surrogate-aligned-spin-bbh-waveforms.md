---
id: surrogate-aligned-spin-bbh-waveforms
title: Surrogate waveform for black hole mergers with spins along the orbit
short: A fast stand-in for the detailed model of the gravitational waves from two black holes spiralling together, trained on supercomputer simulations.
field: astrophysics
tags:
- gravitational waves
- surrogate model
- numerical relativity
- black holes
- waveforms
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Detector analyses could generate a full waveform in milliseconds instead of seconds, so that parameter searches over many events become routine.
target:
- metric: Mismatch between surrogate and held-out numerical relativity waveforms, for total mass above 20 solar masses, worst case over the held-out set
  goal: ≤ 0.5 %
- metric: Mean mismatch against numerical relativity for a held-out set of mass ratios and spins, averaged over all runs
  goal: ≤ 0.1 %
- metric: Time to evaluate one waveform, one 64-core CPU node
  goal: ≤ 10 ms
compute: Training uses a few thousand numerical relativity runs, most of which exist already in public catalogues. Fitting the surrogate needs a few CPU-days.
starting_points:
- name: SXS Collaboration catalogue
  url: https://www.black-holes.org
  note: A public catalogue of numerical relativity simulations of black hole binaries, used for training and testing.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When two black holes spiral together, they emit gravitational waves whose shape encodes their masses and spins. Predicting that shape requires solving Einstein's equations on a supercomputer for each pair of masses and spins. These numerical relativity runs are accurate but costly, and there are far too few of them to cover every case.

Detector analyses need a waveform for many candidate sources, often millions. Simpler analytic models are fast but drift away from the true signal near merger, which is where the detector is most sensitive.

The problem asks for a surrogate model that reproduces the numerical relativity waveforms for black holes with spins aligned to the orbit. It must be built from the simulations, must be tested on runs it has not seen, and must be fast enough to use in a standard parameter search.

## Why it matters

Gravitational-wave analysts use waveform models to estimate the masses and spins of every detected merger. A faster accurate model makes each analysis cheaper and lets them test more of the parameter space.

## The benchmark

Status: **needed**.

Reference waveforms come from numerical relativity runs in the public SXS catalogue. The benchmark keepers hold back a set of runs, chosen after the surrogate is frozen, that were not used to build it. Mismatch is computed against those runs over the detector band, with the standard noise curve. The harness also times one evaluation on the stated CPU node.

## What exists today

Several surrogate models trained on numerical relativity exist for aligned-spin black holes and are used in detector analyses. They reproduce the training runs closely and are well tested over a broad range of mass ratios. Their accuracy is lower for the most extreme mass ratios and spins, where few simulations exist. The mismatch at the most demanding settings is often reported with a stated bound rather than a full map.

## Where to start

Collect the aligned-spin runs from the public catalogue and split them into training and held-out sets. Build a reduced representation of the waveform, for example by fitting a basis of waveforms that depends smoothly on mass ratio and spins, and then fit the coefficients with a smooth regression. Check the mismatch on the held-out runs, and add more simulations where the error is largest. Publish the surrogate in a standard format with its test results.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a surrogate that meets the mismatch line over part of the parameter space, and to a documented map of where the error is largest.
