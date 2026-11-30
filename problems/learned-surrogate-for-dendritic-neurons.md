---
id: learned-surrogate-for-dendritic-neurons
title: Fast learned stand-ins for detailed dendrite models
short: A trained stand-in for a detailed neuron model that runs much faster, stays accurate on unseen inputs, and states where it can be trusted.
field: neuroscience
tags:
- surrogate model
- dendrites
- machine learning
- neuron model
- emulator
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: A network with thousands of detailed cells could run on a workstation, so questions about dendritic computation could be asked at circuit scale.
target:
- metric: Voltage error against the reference detailed model (NEURON), held-out synaptic input patterns the surrogate never saw in training, 99th percentile over time
  goal: ≤ 1 mV
- metric: Spike time error against the reference model on held-out input patterns, mean absolute error
  goal: ≤ 0.5 ms
- metric: Wall time for 1 s of simulated activity for 1,000 cells of about 1,000 synapses each, one H100 GPU
  goal: ≤ 10 s
- metric: Speed-up over NEURON on one 64-core CPU node for one cell with the same inputs
  goal: ≥ 100×
compute: A few GPU-weeks to train several surrogates, plus CPU-days to generate training data from the reference model.
starting_points:
- name: NEURON
  url: https://github.com/neuronsimulator/nrn
  note: Supplies the reference responses that the surrogate is trained and checked against.
- name: PyTorch
  url: https://github.com/pytorch/pytorch
  note: A common framework for training the learned model on GPUs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A detailed neuron model has hundreds of compartments and thousands of synapses, and the voltage in each compartment depends on the others. Simulating this accurately is slow. Because of that cost, large circuit models usually use point neurons, which drop most of the dendritic detail, such as local spikes in dendrites.

The problem is to train a surrogate, a learned model that predicts a cell's voltage and spikes from its synaptic inputs, and matches the detailed model. Hard parts include nonlinear dendritic spikes, the long memory of the cell for past inputs, and generalising to input patterns the training data did not cover.

A good result is a surrogate that is accurate and fast, together with a stated range of inputs where its error is known to be small.

## Why it matters

Circuit modellers who want dendritic detail in networks of thousands of cells are blocked by cost. A group studying cortical pyramidal cells would use a surrogate on day one to run network simulations with dendritic input processing, and keep the detailed model for spot checks.

## The benchmark

Status: **needed**.

Reference data are simulated responses of a published detailed neuron model, run in NEURON on a fixed set of input patterns that is generated before the surrogate is built. The held-out part includes input patterns with other firing rates and synapse placements, and cell models with parameters the training set did not contain. The harness reports voltage and spike error against the reference, the trusted input range, and wall time on one H100 and on one 64-core CPU node.

## What exists today

Point neurons and simplified two-compartment models run fast but lose most dendritic behaviour. Learned surrogates for single neurons appear in research papers, and they often report accuracy only on their own training range. Few have been checked across many cell models or on inputs the training data did not cover, and that is where the main weakness lies.

## Where to start

Generate a broad training set from the reference model, using random synaptic patterns that vary the input rates. Try a sequence model first, such as a recurrent or convolutional network over time, and then a per-compartment model that keeps the cable structure. Test on held-out patterns early, and track the error on rare dendritic spikes separately. Add a confidence measure, such as the spread of an ensemble, so the tool can flag inputs outside its range.

## What counts

Meets the target if the voltage and spike lines pass on held-out patterns and the speed line is met. Partial results earn credit for a surrogate that passes on one cell type, or that meets the error line inside the training range, reported honestly as such.
