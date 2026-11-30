---
id: individual-tree-forest-simulator-continental
title: Individual-tree forest simulator for a whole continent
short: A forest model that tracks every tree across a continent, growth, death and fire included, fast enough to run many climate scenarios.
field: populations
tags:
- forest
- vegetation
- individual-based
- carbon
- simulation
difficulty: 85
benchmark: needed
status: open
reviewed: false
unlocks: Forest managers and carbon accountants could compare harvest, fire and climate scenarios stand by stand, not just regional averages, and see how carbon stocks change over decades.
target:
- metric: 'Agreement with observed tree basal area and stem counts in 500 held-out forest plots, 30 years ahead: mean absolute percentage error'
  goal: ≤ 20%
- metric: 'Agreement with measured carbon stock change in held-out plots: correlation with the measured change'
  goal: ≥ 0.7
- metric: Wall time for 50 simulated years of 10⁸ individual trees across a continent at 1 km resolution, one H100 GPU
  goal: ≤ 12 h
- metric: Licence of the code
  goal: OSI-approved, builds from source
compute: Mostly GPU time for ensemble runs, plus large storage for forest inventory data and climate inputs. Testing on a single region needs one GPU for days.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Forests are made of individual trees that compete for light, water and space. Each one grows, dies and is replaced, and the pattern of these events sets how much carbon a forest holds and how it responds to fire, drought and harvest. Models that follow individual trees capture this competition, and are the best tool for asking how a stand will change under management or climate. Continental-scale estimates, however, usually come from simpler models that average over stands.

The difficulty is scale. A continent-sized simulation must track hundreds of millions of trees, each with its own size and neighbourhood, over decades. Neighbours must be found quickly, light must be shared out correctly, and the results must match forest inventory plots measured over many years.

The problem asks for a tree-level simulator that runs across a continent, reproduces the growth and mortality seen in held-out inventory plots, and gives carbon stock changes that agree with measurements.

## Why it matters

Forest managers and national carbon accountants need stand-level forecasts for reporting and planning. On day one, a forester would run harvest and fire scenarios for a set of stands, compare expected carbon stocks, and choose a rotation length to take into a management plan.

## The benchmark

Status: **needed**.

The reference is the measured tree data in public national forest inventory plots, with repeat measurements of tree size, species and status across several decades. Models are fitted on earlier remeasurements only. The 500 held-out plots and their later measurements are kept by the benchmark keepers and released after the code is frozen. The harness reports stem and basal-area error, carbon change correlation and wall time on one H100 GPU for a continental run.

## What exists today

Individual-based forest models, such as gap models and more recent tree-level simulators, exist and are used in research, usually for a single site or region. Continental models are usually stand-level or process-based and average over tree competition. Individual-tree models at continental scale are rare, and their run time and data needs are high, so most published results come from small areas.

## Where to start

Start with one region's inventory plots and a simple competition-based growth model, and check it on held-out plots. Find neighbours with a spatial grid so each tree only checks nearby trees. Add mortality, then fire, and test each separately. Once one region works, split the continent into tiles and run them in parallel on the GPU. Keep the tiles independent in the fitting step so results are reproducible.

## What counts

Meeting the error, carbon and speed lines earns full credit. Partial credit goes to a simulator that meets the error line on one region but cannot scale to a continent, or that is fast enough but misses the carbon line.
