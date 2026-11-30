---
id: fitting-neuron-models-with-error-bars
title: Fit neuron models to recordings, with honest error bars
short: A tool that tunes a model neuron until it matches real electrical recordings, and reports how sure it is about each setting.
field: neuroscience
tags:
- model fitting
- patch clamp
- uncertainty
- parameter estimation
- electrophysiology
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Each recorded cell type could get a validated model in hours, and papers could state which model features the data really constrain.
target:
- metric: Spike timing error on held-out current-clamp recordings, after fitting on the training cells, mean absolute error against the recorded spikes
  goal: ≤ 2 ms
- metric: Fraction of held-out cells whose fitted model reproduces the standard electrophysiological feature set within the recording's own run-to-run variability
  goal: ≥ 80% of cells
- metric: Coverage of the 95% credible intervals on held-out synthetic cells whose true parameters are known
  goal: ≥ 90%
- metric: Wall time to fit one cell with about 30 free parameters, one 32-core CPU node
  goal: ≤ 6 h
compute: One fit takes a few CPU-hours per cell on a 32-core node. Development needs a few hundred fits on a benchmark set, plus simulation-based checks.
starting_points:
- name: Allen SDK
  url: https://github.com/AllenInstitute/AllenSDK
  note: Loads public patch-clamp recordings and extracts standard features, so the feature set is common ground.
- name: BluePyOpt
  url: https://github.com/BlueBrain/BluePyOpt
  note: An established evolutionary fitting tool, and a fair baseline to beat on uncertainty.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A model neuron has many settings, such as the density of each ion channel and the time constants of its gates. Matching the model to a real recording is an inverse problem. Several different sets of settings can produce nearly the same voltage trace, so the best fit alone can be misleading.

Current workflows use evolutionary search or hand tuning. They return one best set of settings and do not say how well each setting is determined by the data. Fitting many cells also takes days of computer time, which limits how many cell types get careful models.

The problem is to fit models automatically and return a spread of plausible settings for each parameter, flagging the ones the recordings cannot pin down. The result should also hold up when the recording is repeated and when the stimulus changes.

## Why it matters

Modellers who build cell-type libraries and labs that build network models use fitted cells as building blocks. A modeller would run the tool on day one on a set of recorded cells to get validated models and a list of the parameters the recordings leave open.

## The benchmark

Status: **needed**.

Training data are whole-cell current-clamp recordings from public archives such as the Allen Cell Types Database, plus synthetic cells generated from known parameters with a reference simulator. The held-out part is recordings from cells not used in fitting, and synthetic cells whose parameters stay hidden until the code is frozen. The harness scores spike timing, feature match and interval coverage, and reports wall time on one 32-core CPU node.

## What exists today

Evolutionary optimisers such as BluePyOpt, and the fitting pipelines used by large institutes, produce good single fits for many cells. They return one best parameter set rather than a spread, and fitting a large set of cells takes days. Bayesian methods exist but are usually limited to small models. The main gap is honest uncertainty, not fit quality alone.

## Where to start

Start with the Allen SDK to load recordings and extract features, so the feature set is standard. Build a synthetic test set from known parameters, and check that the fitter recovers them before using real data. Compare evolutionary search with simulation-based inference, a method that learns a probability model from many simulations, on a small model, and then scale up. Use a learned surrogate only for the search, and check the final fits with the reference simulator.

## What counts

Meets the target if the spike timing, feature and interval coverage lines pass on the hidden set and the time line is met. Partial results earn credit for correct fits and calibrated intervals on synthetic cells alone, or for coverage on a subset of parameters.
