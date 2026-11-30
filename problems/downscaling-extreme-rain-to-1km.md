---
id: downscaling-extreme-rain-to-1km
title: Downscaling extreme rainfall to 1 km for whole continents
short: A tool that turns coarse climate model rainfall into 1 km rainfall extremes that match radar and gauge observations.
field: climate
tags:
- downscaling
- extreme rainfall
- radar
- gpu
- climate impacts
difficulty: 78
benchmark: needed
status: open
reviewed: false
unlocks: Flood and drainage planners could get 1 km extreme rainfall for any scenario in a long climate run, instead of coarse averages.
target:
- metric: Hourly 1-in-10-year rainfall at held-out radar pixels, relative error vs radar
  goal: ≤ 20%
- metric: Spatial pattern of hourly extremes at held-out pixels, fraction of variance explained
  goal: ≥ 0.6
- metric: Wall time for one continent and one century of daily coarse input, one H100 GPU
  goal: ≤ 1 day
compute: Training on several years of paired radar and coarse fields, GPU-weeks. A scenario takes hours to downscale.
starting_points:
- name: xarray
  url: https://xarray.dev
  note: A common library for the gridded data that climate and radar products use.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Climate models see rainfall on grid cells tens of kilometres wide. Heavy rain falls in narrow bands and cells, and the coarse grid smooths it away, so a model's extremes can be far too weak. Users need rainfall at a scale where floods happen, which means a 1 km or finer picture.

Dynamical downscaling with a convection-resolving model gives realistic extremes, but it is costly for many scenarios. Statistical downscaling is cheap, but it often gets the extremes wrong, and it tends to fail in places the training data did not cover.

This problem asks for a fast downscaling tool, trained on radar and station data, that produces realistic 1 km hourly extremes across a continent and is tested in a region it was not trained on.

## Why it matters

Flood risk studies, sewer design and urban drainage need hourly extremes at fine scale. A downscaling tool that runs across many climate scenarios would let them ask how these extremes change, and where they change most.

## The benchmark

Status: **needed**.

The reference is radar-derived hourly rainfall at 1 km, held out by year and by region. The benchmark keepers hold back one region and a set of years that the tool does not see in training, and add them after the code is frozen. Gauge records are used as a further check.

The harness compares the 1-in-10-year hourly rainfall and the spatial pattern of extremes with the radar, and reports the wall time for one continent and a century of daily input on one H100 GPU.

## What exists today

Bias correction and statistical downscaling are used in climate impact studies. Dynamical downscaling by convection-resolving models is accurate for extremes, but costly. Learned downscalers exist for daily temperature and precipitation. Hourly 1 km extremes across a continent, with tests in regions not seen during training, are much harder and less established.

## Where to start

Train on paired coarse and radar fields for several years in one region. Include terrain and the coastline as predictors. Predict the distribution of rainfall rather than only its mean. Test on a held-out region. Use bias correction alone as the baseline, and show the gain over it.

## What counts

Meeting all three targets is a full solution. A tool that matches the typical rainfall but misses the extremes earns partial credit for the speed target.
