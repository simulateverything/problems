---
id: ringdown-overtone-spectroscopy-pipeline
title: Ringdown pipeline that fits overtones of the final black hole
short: A tool that reads the final ringing of a merged black hole and fits several of its tones, to test whether the remnant is the black hole that general relativity predicts.
field: astrophysics
tags:
- ringdown
- quasinormal modes
- black hole spectroscopy
- gravitational waves
- inference
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: Tests of general relativity from black hole ringdowns could use several tones, not just the strongest one, with consistent error bars across all events.
target:
- metric: Recovery of injected frequencies and damping times for the first two overtones in simulated ringdowns, mean relative error
  goal: ≤ 5 %
- metric: Coverage of 90 % credible intervals for the recovered tones on held-out simulated ringdowns, fraction inside the interval
  goal: ≥ 85 %
- metric: Wall time for one ringdown analysis with 10⁵ likelihood evaluations, one 64-core CPU node
  goal: ≤ 2 hours
compute: Injection studies need a few thousand simulated ringdowns and a modest CPU job. The pipeline itself runs on a node.
starting_points:
- name: bilby
  url: https://github.com/bilby-dev/bilby
  note: An open Bayesian inference library that can host the ringdown likelihood.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

After two black holes merge, the new black hole rings like a struck bell. The ringing is a sum of damped tones whose frequencies and damping times depend only on the mass and spin of the final black hole. Measuring several tones would test whether the object is the black hole that general relativity predicts.

The strongest tone is usually measured, but the weaker overtones are hard to find in noisy data. Fits that include them can be unstable, and their error bars depend on the start time chosen for the ringdown.

The problem asks for a pipeline that fits the overtones in a ringdown with honest uncertainties, and that does not depend on arbitrary choices of start time. It must recover injected tones and must give coverage that holds on held-out simulations.

## Why it matters

Physicists testing general relativity use these fits to check the black hole description. A consistent method across events makes it possible to combine results and compare them honestly.

## The benchmark

Status: **needed**.

Reference tones come from the known quasinormal-mode frequencies and damping times for each injected final black hole. The benchmark keepers hold back a set of simulated ringdowns, with noise and start times chosen after the pipeline is frozen. The harness reports recovery error for the first two overtones, interval coverage on the held-out set, and the time for one analysis on the stated CPU node.

## What exists today

Ringdown fits with the fundamental tone are routine in gravitational-wave analyses. Fits with overtones have been reported for a few loud events, but results depend on the start time and on the noise model, and the statistical reliability of the weaker tones is still debated.

## Where to start

Write the ringdown model as a sum of damped sinusoids with the known overtone frequencies, and set a prior that ties the tones to the final mass and spin. Inject simulated ringdowns with known tones and check recovery across a range of signal strengths. Test the sensitivity to start time and report a method that removes the dependence. Check coverage on held-out simulations and publish the pipeline.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a pipeline that recovers the fundamental tone within the error line, and to a documented start-time sensitivity test.
