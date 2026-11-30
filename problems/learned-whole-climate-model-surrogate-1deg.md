---
id: learned-whole-climate-model-surrogate-1deg
title: A learned surrogate for a whole global climate model at 1°
short: A trained model that stands in for a full global climate model at 1°, with all its components, and runs a century in hours.
field: climate
tags:
- climate emulator
- surrogate
- earth system
- long runs
- stability
difficulty: 85
benchmark: needed
status: open
reviewed: false
unlocks: Climate projections could explore many forcing scenarios and parameter settings, each run in hours, with the full model used only to check the result.
target:
- metric: Global mean surface temperature, 2070 to 2100 mean, vs the full model under a held-out forcing scenario
  goal: within 0.2 K
- metric: Regional precipitation change over Europe and South Asia, RMSE vs the full model, held-out scenario
  goal: ≤ 0.3 mm per day
- metric: Drift in global mean temperature over 500 emulated years, held-out forcing
  goal: ≤ 0.1 K
- metric: Wall time for one century at 1°, one H100 GPU
  goal: ≤ 2 h
compute: Full model ensembles for training, which are the main cost. Each emulated century then takes hours on one GPU.
starting_points:
- name: E3SM
  url: https://github.com/E3SM-Project/E3SM
  note: An open full Earth system model, to supply training runs and the reference.
- name: NeuralGCM
  url: https://github.com/neuralgcm/neuralgcm
  note: A hybrid model that shows long atmosphere runs can be stable with learned parts.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A full climate model is the best tool for asking how the climate will respond to a set of forcings, but it takes weeks of computing for a century. Many questions need dozens of such runs. Simpler models are fast, but they miss the links between the atmosphere, ocean, land and ice that matter for the answer.

A learned surrogate of the whole model would give the same answer, much faster. It must represent every component and their links, keep the budgets closed, and stay stable for centuries. Errors tend to appear slowly, and short tests can miss them completely.

This problem asks for a learned surrogate of a global climate model at 1°, covering all main components, that matches the full model on held-out forcing scenarios and runs a century in hours.

## Why it matters

Climate projection and policy studies need many scenarios and many uncertain settings. A surrogate that matches the full model, and that is checked against it, would let groups explore the space of outcomes and focus the full model on the cases that matter.

## The benchmark

Status: **needed**.

The reference is a full global climate model run at 1°, with a set of forcing scenarios. The benchmark keepers hold back one scenario from training, and generate a second held-out scenario from the frozen full model after the code is frozen. The surrogate is compared with the full model's temperature and precipitation, and its budgets and drift are checked over 500 years.

The harness reports the end-of-century temperature error, the regional precipitation error, the drift over 500 years, and the wall time for one century on one H100 GPU.

## What exists today

Learned emulators exist for the atmosphere and for some Earth system variables, and hybrid models show that learned atmospheres can run for long periods. A learned surrogate for the whole coupled system, with the ocean, land and ice, that matches the full model under held-out forcing and stays stable for centuries, is not yet shown in open work.

## Where to start

Start with the atmosphere, using a learned model trained on the full model's output under one scenario. Add the ocean surface and the land as slower components. Check each component's budget and drift separately. Test the coupled surrogate on a held-out scenario for the first century. Only then extend to the full set of components and the 500-year test.

## What counts

Meeting all four targets is a full solution. A surrogate that matches the mean temperature but drifts over centuries earns partial credit for the temperature and speed targets.
