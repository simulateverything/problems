---
id: tls-loss-prediction-from-surface-participation
title: Predicting resonator quality factors from surface loss models
short: A model that estimates how much energy a superconducting resonator loses to defects on its surfaces, before the chip is measured.
field: quantum-tech
tags:
- superconducting
- quality factor
- two-level systems
- dielectric loss
- materials
- resonator
difficulty: 62
benchmark: needed
status: open
reviewed: false
unlocks: Materials and process teams could compare surface treatments on a computer and see which ones change the coherence limit.
target:
- metric: Predicted vs measured single-photon quality factor across held-out device batches, mean absolute error on a log scale
  goal: ≤ 0.3 decades
- metric: Fraction of held-out resonators predicted within a factor of 2 of the measured quality factor
  goal: ≥ 80%
- metric: Time per design evaluation, one 8-core CPU node
  goal: ≤ 10 min
compute: Calibration needs field simulations of several hundred resonator geometries and a database of measured devices. Per-design evaluation should be quick once the surface participation numbers are cached.
starting_points:
- name: Palace
  url: https://github.com/awslabs/palace
  note: Open finite-element solver that can compute the field distribution and surface participation of a resonator.
- name: scqubits
  url: https://github.com/scqubits/scqubits
  note: Open package that already includes common formulas for loss in a transmon, useful as a comparison point.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Superconducting resonators and qubits lose energy mainly through defects at their surfaces and interfaces. These are tiny two-level systems, often in amorphous oxide layers, that absorb microwave energy and let it leak away. The rate of loss depends on how much of the electric field sits in the lossy layers, the surface participation, and on the loss properties of each interface. Two chips with the same design can have very different lifetimes because of their surface processing.

Today, many teams measure quality factors after fabrication and then guess which surface change would help. Simple models exist, but they often fit one batch of devices and fail on the next. Real treatments, cleaning steps and oxide thicknesses are not always known.

The open problem is a loss model that takes a resonator design and a described surface stack, and predicts the quality factor. It should be calibrated on measured data and then tested on batches it has not seen.

## Why it matters

Groups that fabricate superconducting resonators and qubits use this kind of model to choose cleaning recipes, film thicknesses and layout geometry. A model that predicts which change will raise the quality factor saves many fabrication cycles.

## The benchmark

Status: **needed**.

Measured single-photon quality factors come from published or shared resonator datasets, and each device is linked to its field simulation and layer description. The model is calibrated on a set of device batches and tested on batches from other fabrication runs that were not used for calibration. The harness reports the log-scale error, the fraction within a factor of two, and the evaluation time on an 8-core CPU node. The held-out part is a hidden set kept back by the benchmark keepers, and it is generated after the code is frozen.

## What exists today

Participation-based loss models are widely used and explain much of the spread in quality factors across a batch. They break down when surface chemistry, oxide growth or fabrication steps vary between batches, and the material parameters are often fitted rather than measured. Open tools for the field simulation exist, but there is no common open loss model that is tested on held-out batches. Predictions within a factor of two are possible for some families of resonators, and reliable predictions across fabs are not established.

## Where to start

Use an open field solver to compute the electric field in each metal and oxide layer for a set of resonator designs. Fit a simple loss model with one term per interface, and check the fit on a separate set of batches. Include a prior on each material parameter from independent measurements, and report how the uncertainty grows when a layer is unknown. Compare against a plain constant-loss-tangent model to show what the extra terms buy.

## What counts

Meets the target when the log-scale error and the within-factor-of-two fraction are both met on held-out batches. Partial credit is given for a model that meets the error line on the calibration batches only, or that predicts the trend across designs correctly but not the absolute level.
