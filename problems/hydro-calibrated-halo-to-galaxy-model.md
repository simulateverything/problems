---
id: hydro-calibrated-halo-to-galaxy-model
title: A hydro-calibrated machine learning model for halo galaxies
short: A learned model that predicts the galaxies in each halo from its history and environment, trained on full hydrodynamic simulations.
field: cosmology
tags:
- machine-learning
- galaxy-assignment
- halo-properties
- hydrodynamics
- surrogate
difficulty: 73
benchmark: needed
status: open
reviewed: false
unlocks: Galaxy catalogs for any cosmology could be made from halo catalogs alone, which would replace costly hydrodynamic runs for many survey tasks.
target:
- metric: Stellar mass of central galaxies vs full hydrodynamic runs on held-out simulations, halos above 10¹¹ solar masses
  goal: within 0.1 dex
- metric: Galaxy stellar mass function vs full hydrodynamic runs on held-out simulations, measured on one H100 GPU
  goal: ≤ 5% per bin
- metric: Time to predict galaxies for a 1024³-particle halo catalog, one H100 GPU
  goal: ≤ 10 min
compute: A GPU cluster for training data and training. Full hydrodynamic runs are the main cost, and many are needed.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Full hydrodynamic simulations give the galaxies in each halo, but each one costs a great deal. Mock catalogs need many cosmologies. A model that predicts galaxy properties from halo properties could replace the runs for many tasks, if it generalises well.

The model needs to know more than the current halo mass. Halo history, environment and assembly time all affect the galaxies, and the training data must cover them. The model's errors also add up across a survey, so a small bias in the central galaxies can shift the mass function.

The ask: a learned model that predicts central and satellite stellar masses from halo catalogs, matches full hydrodynamic runs on held-out simulations, and runs in minutes on one GPU for a large catalog.

## Why it matters

Survey teams need galaxy catalogs for many cosmologies and cannot afford a full run for each. On day one, a team would use the model to produce catalogs across a grid of cosmologies and compare the stellar mass functions with the runs they have.

## The benchmark

Status: **needed**.

Training data comes from full hydrodynamic simulations with seeds fixed before training. Held-out simulations are chosen after the model is frozen, and fresh seeds are used for the final test. The harness reports the central stellar mass error above 10¹¹ solar masses, the stellar mass function difference, and the prediction time for a 1024³-particle catalog on one H100 GPU.

## What exists today

Machine-learned models of galaxy properties exist and reproduce stellar masses well in tests on a few simulations. Their generalisation to new cosmologies and to other simulation codes is less often shown. Errors in the tails of the mass function are reported less often than the average, and training sets are costly to build.

## Where to start

Collect halo catalogs and galaxy properties from a set of full simulations, and hold out a few for testing. Train a simple model on halo mass and two extra properties, and check the central stellar mass error on the held-out runs. Add halo history and environment, and check which features matter. Measure the stellar mass function error in each bin, and add training data where it is largest.

## What counts

A solution meets the target when the central mass, stellar mass function and time lines are all met. Partial credit goes to a model that meets the central mass line on held-out runs of one cosmology, or one that meets the function line in a narrower mass range.
