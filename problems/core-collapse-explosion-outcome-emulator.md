---
id: core-collapse-explosion-outcome-emulator
title: Emulator for core-collapse explosion outcomes from progenitor structure
short: A learned model that predicts whether a massive star explodes, and how energetic the explosion is, from the star's structure before it collapses.
field: astrophysics
tags:
- core-collapse
- explodability
- emulator
- progenitors
- machine-learning
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Population studies could predict which massive stars explode and which collapse to black holes, without running a full explosion simulation for each star.
target:
- metric: Explode or collapse classification vs 2D or 3D explosion simulations, held-out progenitors
  goal: ≥ 90% accuracy
- metric: Explosion energy vs the simulations it copies, held-out progenitors, relative error
  goal: ≤ 30%
- metric: Time to classify one progenitor, one laptop CPU
  goal: ≤ 1 s
compute: Training data come from a few hundred two-dimensional explosion simulations on a cluster for a few months. Training runs on a single GPU. Prediction runs on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Whether a massive star explodes after its core collapses depends on the structure of the star just before collapse, such as the density and entropy profile around the core. Explosion simulations show this, but each one needs a large computer for weeks. Population studies need the outcome for many progenitors, so they rely on simple criteria that are fitted to a few models. An emulator could learn the link between the pre-collapse structure and the explosion outcome from a set of simulations, and give the outcome for a new star in seconds. The task is to build a classifier and an energy predictor that match the simulations on held-out progenitors, and that flag progenitors outside the training range.

## Why it matters

Population synthesis of neutron stars and black holes needs to know which stars explode and how much energy they release. An emulator gives these teams a physically trained prediction in place of a hand-set criterion.

## The benchmark

Status: **needed**.

Training outcomes come from two-dimensional explosion simulations of many progenitors, with published pre-collapse structures from stellar evolution models. Held-out progenitors are chosen after the emulator is frozen and include some from a different mass range. The harness reports the classification accuracy, the energy error against the simulations, and the time for one prediction on one CPU core.

## What exists today

Simple compactness and entropy criteria are widely used to predict explodability. They reproduce the overall trend across progenitor masses but misclassify a fraction of stars. Two-dimensional simulations of the explosions exist for a few hundred progenitors, and machine learning classifiers have been trained on them with mixed results outside the training set.

## Where to start

Begin with the compactness parameter of a set of progenitors and the outcome of their 2D simulations. Fit a classifier with that input and check the accuracy on held-out stars. Add the entropy and density profile features and the energy predictor. Report which progenitors lie outside the training range.

## What counts

Meeting the target means 90% classification accuracy and an explosion energy within 30% on held-out progenitors, in under a second per star on one CPU core. Partial credit goes to a classifier that reaches the accuracy target alone.
