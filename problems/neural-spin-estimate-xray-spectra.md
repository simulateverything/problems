---
id: neural-spin-estimate-xray-spectra
title: Neural posterior estimate of black hole spin from X-ray spectra
short: A learned inference tool that reads a measured X-ray spectrum and returns a spin estimate, with an honest range of uncertainty.
field: astrophysics
tags:
- spin
- x-ray spectra
- simulation-based inference
- neural networks
- black holes
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Spin estimates could be produced for every observation in an archive in minutes, with uncertainties that reflect the model and the data quality.
target:
- metric: Coverage of the 68 % posterior intervals on simulated spectra not used in training, fraction inside the interval
  goal: ≥ 60 %
- metric: Mean absolute error in spin on the same simulated set
  goal: ≤ 0.05
- metric: Time to produce a posterior for one observation, one laptop CPU
  goal: ≤ 1 min
compute: Generating the training set needs a few hundred thousand model spectra, which is a CPU-cluster job of a day or two. Training the network takes a few GPU-hours.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The spin of a black hole can be estimated from the shape of its X-ray spectrum, because spin changes how the disk's light is bent and shifted. The estimate depends on the disk model, the inclination, and the way the instrument records the light. Standard fitting gives a best value and an error, but these errors can be misleading when the model is far from the data.

A different approach is to train a learned model on many simulated spectra with known spin. The learned model then gives a full probability for the spin of a new spectrum. Such a method is fast once trained, but it is only as good as the simulations and the way they cover the parameter space.

The problem asks for a learned inference tool that returns honest posterior distributions for spin from measured spectra. Its coverage must hold on simulated data it was not trained on.

## Why it matters

X-ray astronomers would use these posteriors to compare the spins of many black holes with a single, consistent method. Theorists would use the spin distribution to test models of how black holes grow.

## The benchmark

Status: **needed**.

Training uses simulated spectra from a public thin-disk model, with instrument responses applied. A set of simulated spectra is held back by the benchmark keepers, generated after the tool is frozen, and used to check coverage and error. Known spectra from a published fitting campaign provide a second check. The harness reports coverage, error and the time per observation on the stated CPU.

## What exists today

Standard spectral fitting gives spin estimates with error bars, but the bars depend on the assumed model and on the statistical method. Some groups have applied learned inference to spectra in other contexts, but simulation-based spin inference with checked coverage is uncommon. Comparisons between fitting methods often find differences larger than the stated errors.

## Where to start

Choose a thin-disk spectral model and generate a large set of simulated spectra over the range of spin, inclination and luminosity. Include the instrument response. Train a neural posterior estimator on these spectra. Check the coverage on held-back simulated spectra and widen the posteriors where needed. Compare the results with standard fits on a set of observed spectra. Publish the trained model and the test results.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a model that meets the coverage line for part of the spin range, and to a documented comparison with standard fits on real spectra.
