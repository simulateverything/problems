---
id: connectome-to-runnable-spiking-model
title: From a wiring diagram to a runnable spiking model
short: Software that turns a measured map of neuron connections into a runnable model with realistic cell types, without hand-setting every parameter.
field: neuroscience
tags:
- connectome
- network model
- cell types
- spiking model
- model building
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: A new connectome could become a runnable model in days, so modellers could test what the wiring alone predicts before adding guesses.
target:
- metric: Cell type assignment accuracy against a hand-labelled reference atlas, held-out cells
  goal: ≥ 90% correct
- metric: Connection probability error against the measured connectome, per cell-type pair, held-out cell pairs, mean absolute error
  goal: ≤ 0.05
- metric: Firing rate error of the built model against recorded spontaneous activity from the same region, mean absolute error
  goal: ≤ 2 Hz
- metric: Wall time to build a model of 10⁵ neurons from the connectome, one 32-core CPU node
  goal: ≤ 2 h
compute: Building a model takes CPU-hours to a day. Tuning takes a few GPU-days. The data come from public connectome releases.
starting_points:
- name: BMTK
  url: https://github.com/AllenInstitute/bmtk
  note: A toolkit for building and running network models from connectome-style data.
- name: NEST
  url: https://github.com/nest/nest-simulator
  note: A simulator that can run the networks the pipeline builds.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A connectome is a map of which neuron connects to which, and how strongly. Using it in a simulation requires several choices that are often made by hand: which neurons are which cell type, how each cell is modelled, how synapses are sized, and how the network is set to a realistic activity level. Each choice is a source of error, and the same map can give very different models.

The problem is to build a pipeline that takes a connectome with cell classes and synapse counts and produces a runnable model in which every choice is documented. The pipeline should check that the model's connection statistics match the map, and that its activity is in a plausible range without being fitted to the activity it will later be tested against.

## Why it matters

Modellers of insect and mouse circuits use connectomes to ask what the wiring predicts. A group that has just received a new dataset would build a first model on day one and use it to test a circuit hypothesis before any recordings exist.

## The benchmark

Status: **needed**.

The reference is public connectome releases with cell-type labels, and separately, recordings of spontaneous activity from the same region. The harness holds out a set of cells and cell pairs from the connectome and checks predicted connection probabilities against the measured ones. The activity target uses recordings the pipeline does not see until the model is frozen. The harness reports accuracy, error and build time on one 32-core CPU node.

## What exists today

BMTK and NEST can run models built from connectome data, and several published pipelines build such models for specific datasets. These are usually tied to one dataset and need manual tuning of cell models and activity levels. The steps of building a model are well understood, but a general, documented pipeline that checks itself against held-out data is not yet standard practice.

## Where to start

Pick one public connectome with cell-type labels and a small region. Write the pipeline so that every choice is a named step with a default. Check connection probabilities first, then cell models, then the global activity level. Hold out one part of the map from every step. Record each decision, so that a user can see which steps shaped the output.

## What counts

Meets the target if the connection and firing rate lines pass on held-out data and the build time is met. Partial results earn credit for a correct build on one dataset, or for the connection line alone.
