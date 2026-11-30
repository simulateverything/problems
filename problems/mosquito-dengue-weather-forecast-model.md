---
id: mosquito-dengue-weather-forecast-model
title: Weather-driven model of mosquito-borne outbreaks
short: A simulator that links daily temperature and rainfall to mosquito numbers and dengue cases, so officials can plan ahead of a season.
field: populations
tags:
- vector-borne
- dengue
- mosquito
- climate
- epidemiology
difficulty: 58
benchmark: needed
status: open
reviewed: false
unlocks: Local health teams could see weeks ahead when weather is favouring mosquito growth in their district, and time spraying and clinic staffing to match.
target:
- metric: 'Accuracy of weekly dengue case counts four weeks ahead, against surveillance counts from held-out seasons: mean absolute scaled error relative to a seasonal-naive baseline'
  goal: ≤ 0.8
- metric: 'Accuracy of simulated adult mosquito density against field trap counts in held-out districts: correlation with observed counts'
  goal: ≥ 0.6
- metric: Wall time for a 20-year daily simulation of 500 districts, one 16-core CPU node
  goal: ≤ 15 min
- metric: Licence of the code
  goal: OSI-approved, builds from source
compute: CPU work for the simulator and for fitting, with one GPU useful for ensemble runs. The inputs are public gridded weather records and case data, which need moderate storage.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Dengue and similar diseases are spread by mosquitoes, and the mosquitoes depend on the weather. Warm, wet conditions speed up their development and lengthen the time they survive, while very hot or very dry periods can shrink their numbers. Cases follow mosquito numbers with a lag, so a model that tracks both can give early warning. Many districts have no such model, and the ones that exist are often built for one place and not checked elsewhere.

Building this is hard because the link between weather and mosquitoes is nonlinear and changes with breeding sites, water storage and human behaviour. Case records are incomplete, and some seasons contain outbreaks the model has never seen. A tool that is fast but fits only one district is of limited use.

The problem asks for a weather-driven simulator that tracks mosquito life stages and links them to human cases. It should forecast cases several weeks ahead, reproduce field trap counts in districts it was not fitted to, and run across hundreds of districts on ordinary hardware.

## Why it matters

District health offices and vector-control teams plan spraying, testing capacity and public messaging weeks in advance. On day one, a team would feed the latest weather forecast and recent case counts into the model, then decide which districts to prepare for a rise in cases.

## The benchmark

Status: **needed**.

The benchmark combines public gridded weather reanalysis, national dengue surveillance counts and measured mosquito trap records from several regions. Models are fitted on earlier seasons only. The held-out seasons, and a set of districts left out of fitting, are chosen and kept by the benchmark keepers, and their data are released only after the code is frozen. The harness reports forecast error, trap-count correlation and wall time on a 16-core CPU node.

## What exists today

Several weather-driven mosquito and dengue models exist, from process-based life-cycle models to statistical forecasts that use climate indices. Statistical forecasts are fast and often do well in the district they were fitted to, but transfer poorly across regions. Process models carry more biology but have many parameters that are hard to estimate, and few have been checked across many districts and seasons.

## Where to start

Begin with a simple life-stage model for one district, using temperature-dependent development rates from the published literature on the species of interest, and check it against trap counts. Then add a lagged link to cases and fit it to earlier seasons only. Use a seasonal-naive baseline for every forecast score so improvements are measured honestly. Try a hierarchical fit across districts to share strength between places with few records. Keep the district holdout fixed from the start.

## What counts

Meeting all three accuracy and speed lines earns full credit. Partial credit goes to a model that beats the seasonal-naive baseline on held-out seasons but misses the trap-count line, or to a single-district version that meets the accuracy line.
