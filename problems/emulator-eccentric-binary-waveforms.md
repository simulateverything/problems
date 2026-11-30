---
id: emulator-eccentric-binary-waveforms
title: Fast emulator for gravitational waves from eccentric black hole pairs
short: A fast model of gravitational waves from pairs of black holes whose orbits are not circular, which current detector models handle poorly.
field: astrophysics
tags:
- gravitational waves
- eccentricity
- emulator
- numerical relativity
- waveforms
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: Searches for binaries in dense star clusters, where orbits keep some eccentricity, could use accurate templates instead of ignoring eccentricity or accepting large mismatches.
target:
- metric: Mismatch between emulator and held-out numerical relativity waveforms with eccentricity, worst case over the held-out set
  goal: ≤ 2 %
- metric: Mean mismatch against numerical relativity for held-out eccentric runs, averaged over all runs
  goal: ≤ 0.5 %
- metric: Time to evaluate one waveform, one 64-core CPU node
  goal: ≤ 50 ms
compute: Training needs a set of eccentric numerical relativity runs, which are expensive and few in number, plus a few GPU-days for fitting.
starting_points:
- name: SXS Collaboration catalogue
  url: https://www.black-holes.org
  note: A public catalogue of numerical relativity runs, some of which include eccentric orbits.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most black hole pairs that merge in the detectors' band are expected to have nearly circular orbits. Pairs formed in dense star clusters can keep some eccentricity, meaning their orbits are stretched. Their waves then have a different shape, with bursts at each close pass, and the models that detector searches use leave out much of this.

Numerical relativity can simulate eccentric mergers, but each run is very expensive and the number of runs with large eccentricity is small. Analytic approximations work well far from merger but fail near it.

The problem asks for a fast emulator that reproduces eccentric waveforms across the full inspiral and merger, tested on runs that were not used to build it. It must reduce to the circular model when the eccentricity is zero.

## Why it matters

Analysts who search for mergers in clusters and in active galactic nuclei need accurate eccentric templates. Without them, true signals can be missed or their masses misestimated.

## The benchmark

Status: **needed**.

Reference waveforms come from eccentric numerical relativity runs in public catalogues. The benchmark keepers hold back a set of eccentric runs, chosen after the emulator is frozen, that were not used in training. Mismatch is computed over the detector band with the standard noise curve. The harness also checks the circular limit and times one evaluation on the stated CPU node.

## What exists today

A few eccentric waveform models exist, mostly built from analytic approximations that are accurate far from merger. Numerical relativity catalogues with eccentricity are growing but are still small. Accuracy at high eccentricity and near merger is limited, and detector searches rarely include eccentric templates.

## Where to start

Collect the eccentric runs from the public catalogue and set aside a held-out set. Build a model that combines an analytic eccentric inspiral with a fit to the simulations near merger, and check its circular limit. Fit a reduced representation of the waveform with a smooth regression over eccentricity, mass ratio and spins. Report the mismatch on the held-out runs and add simulations where errors are largest. Publish the emulator and its test results.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a model that meets the mismatch line for low eccentricity, and to a documented circular-limit check.
