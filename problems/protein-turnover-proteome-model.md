---
id: protein-turnover-proteome-model
title: Proteome turnover model predicting protein half-lives
short: A model that estimates how long each protein lasts in a cell, using only the rates of making and breaking it down.
field: cells
tags:
- proteome
- turnover
- protein-degradation
- half-life
- ode
difficulty: 29
benchmark: needed
status: open
reviewed: false
unlocks: Labs could predict which proteins will accumulate or vanish after a gene is switched off, and plan time-course experiments without measuring every protein first.
target:
- metric: Rank correlation of predicted half-lives with measured half-lives in a human cell line, on held-out proteins
  goal: Spearman ρ ≥ 0.6
- metric: Time to simulate proteome-wide turnover for 10,000 proteins over 48 hours, one 16-core CPU node
  goal: ≤ 5 min
- metric: Predicted change in protein level after a 50% drop in mRNA, compared with measured changes on held-out proteins, mean absolute error
  goal: ≤ 0.2 log₂ units
compute: A 16-core CPU node for simulation. Calibration uses public pulse-labelling and proteomics data, which are modest in size.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Every protein in a cell is made and broken down at its own rate. A protein's half-life, the time it takes for half of it to disappear, can range from minutes to days. These rates decide how fast a cell responds when a gene is switched on or off. A change in mRNA takes time to reach the protein, and the delay depends on how long the protein lasts.

Measuring turnover for every protein is slow and costly, with labelling experiments covering only part of the proteome in any one study. Models that predict half-lives from sequence features, such as the presence of degradation tags, exist but are not accurate across cell types. Turnover also depends on the amount of machinery available for degradation, which changes with growth and stress.

The ask is a proteome-wide turnover model that predicts half-lives on held-out proteins and reproduces measured protein changes after a change in mRNA. It should run for the whole proteome in minutes on a standard CPU node, so it can be used inside larger cell simulations and in experiment planning.

## Why it matters

Proteomics groups and systems biologists would use it on day one. They could predict which proteins will drop after a knockdown or a drug, and check whether an observed delay in protein change is caused by slow turnover or by slow transcription.

## The benchmark

Status: **needed**.

Reference data come from public pulse-labelling and proteomics time courses in a human cell line, with proteins split by a random but fixed seed into calibration and held-out sets. A set of proteins from a later study, released after the model is frozen, is kept by the benchmark keepers as a blind test. The harness reports rank correlation, the error in predicted protein change after transcription is cut, and wall time on one 16-core CPU node.

## What exists today

Several public half-life datasets exist, and sequence-based predictors have been published for some cell types. Mechanistic ODE models of turnover fit single proteins well but are seldom run at proteome scale. Predictions transfer poorly between cell types, and the link between turnover and cellular degradation capacity is not captured by most current tools. The honest state is useful for rough ranking and weak for precise levels.

## Where to start

Begin with a simple two-rate model for each protein, fitted to a public pulse-labelling dataset from one cell line. Add a shared degradation-capacity term that depends on growth rate, and test whether it improves prediction on proteins not used for fitting. Use sequence features as priors only if they help on the held-out set. Solve each protein's equation in closed form where possible so the proteome-wide run stays fast.

## What counts

The target is met if held-out Spearman correlation is at least 0.6 and the proteome-wide run takes under five minutes on a 16-core node. Partial credit goes to a per-protein model that matches measured half-lives, and to a predictor of the change after transcription is cut that beats a fixed-half-life baseline.
