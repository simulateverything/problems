---
id: bayesian-calibration-fission-models
title: A Bayesian calibration pipeline for fission model parameters
short: A workflow that tunes the parameters of fission models against measured data, and reports honest uncertainty on the predictions.
field: nuclear
tags:
- fission
- bayesian
- calibration
- uncertainty
- emulator
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Evaluators could publish fission predictions with error bars that follow from the data, and update them whenever a new measurement arrives.
target:
- metric: Prediction error on 20 held-out fission observables (yields, energies, barriers), mean absolute error relative to measured values
  goal: ≤ 5 %
- metric: 'Coverage: fraction of held-out measurements that fall inside the 90 % predictive interval'
  goal: ≥ 85 % and ≤ 95 %
- metric: Wall time to calibrate against the full training set, one H100 GPU plus one 64-core CPU node
  goal: ≤ 48 h
- metric: 'Interface: runs three different model codes through one input format, pass or fail'
  goal: pass
compute: Several thousand model runs or emulator evaluations for the calibration, plus a Markov chain Monte Carlo run on the emulator. Mostly GPU time for the emulator fit.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Fission models have many parameters. Fitting them one at a time gives single values with no error bars, and the predictions for unmeasured nuclei can look more certain than they are. A Bayesian calibration instead finds all the parameter sets that fit the data, and turns them into a range of predictions. Emulators can stand in for slow model codes during the search. The ask is an open pipeline that works with more than one fission model. It should take a model, a set of measurements and a list of predictions, and return calibrated predictions with intervals that cover held-out data at the stated rate.

## Why it matters

Evaluators and reactor data groups need predictions with error bars, not single numbers. On day one, a user points the pipeline at a model code and gets calibrated yields with an uncertainty band for the nuclei they care about.

## The benchmark

Status: **needed**.

Reference data are measured fission yields, total kinetic energies and barriers from public compilations. The data are split by whole nuclei into training and held-out sets. Twenty observables form a blind, held-out set that benchmark keepers hold back and the author never sees. The harness scores prediction error and interval coverage on them, then times the calibration on the reference hardware.

## What exists today

Bayesian calibration of nuclear models is used by several research groups, often with emulators in place of slow codes. Published studies usually cover one model and a few observables. A reusable pipeline that works across model codes and reports coverage on held-out data is not yet common.

## Where to start

Pick one fast model code and one type of observable. Build an emulator of that observable over the parameter space, such as a Gaussian process or a small neural network, and check its accuracy on withheld runs. Run a Markov chain Monte Carlo on the emulator with broad priors. Check coverage on a held-out set before adding a second observable. Define one input format for models, so that a second code can be added without changing the fitting code.

## What counts

Meeting the target means passing all four lines on the held-out observables. Partial credit goes to a pipeline that calibrates one model code and reports correct interval coverage for one observable type.
