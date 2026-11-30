---
id: zeeman-field-strength-inference-pipeline
title: Inference pipeline for magnetic field strength from Zeeman splitting
short: A tool that reads the split spectral lines of a star-forming cloud and returns the strength of its magnetic field, with honest uncertainties.
field: astrophysics
tags:
- zeeman effect
- magnetic fields
- spectral lines
- inference
- molecular clouds
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Surveys of star-forming clouds could map magnetic field strength across many regions with one method, so that field strength can be compared with what simulations predict.
target:
- metric: Recovery of injected field strength from synthetic spectra with known field, mean absolute error in microtesla
  goal: ≤ 5 µT
- metric: Coverage of 68 % intervals on synthetic spectra not used in calibration, fraction inside
  goal: ≥ 60 %
- metric: Time to fit one spectrum, one laptop CPU
  goal: ≤ 1 min
compute: Synthetic tests need a few thousand spectrum models on a laptop. Fitting real spectra is light.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A magnetic field splits some spectral lines of molecules into several components, a effect called the Zeeman effect. The size of the split is proportional to the field along the line of sight. Measuring it is one of the few direct ways to find the strength of the field in a cloud.

The split is small compared with the width of the line, and the measurement is often close to the noise. Fitting the lines with a simple model can give biased or overconfident answers, especially when the field is weak or the gas is turbulent.

The problem asks for an inference pipeline that reads observed spectra, models the Zeeman split with the right line physics, and returns a field strength with honest uncertainty. It must recover known fields in synthetic tests and must report when the field is not measured.

## Why it matters

Star-formation astronomers use field strengths to judge whether magnetic fields can slow the collapse of clouds. Simulation groups use the measured values to check their field models.

## The benchmark

Status: **needed**.

Synthetic spectra are built with a public line-radiative-transfer approach using known fields and turbulence. A set of synthetic spectra is held back by the benchmark keepers, generated after the pipeline is frozen. The harness reports the field recovery error and the coverage on that set, and times one fit on the stated CPU.

## What exists today

Zeeman measurements of cloud fields exist for a limited number of regions, and fitting methods are used in individual studies. Results depend on the line model and on how turbulence is treated. Few methods are tested on blind synthetic spectra with stated coverage, so the reliability of weak-field detections is hard to judge.

## Where to start

Write the line model for the Zeeman split with the correct polarisation components, and add turbulent broadening. Generate synthetic spectra with known fields across the noise levels of current surveys. Fit them with the pipeline and measure recovery and coverage on a held-back set. Report the field strength below which the pipeline cannot reliably measure. Publish the pipeline and its tests.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a pipeline that meets the recovery line for strong fields, and to a documented detection limit.
