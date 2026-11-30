---
id: coupled-earth-system-assimilation-seamless
title: Coupled atmosphere, ocean and land assimilation for seamless forecasts
short: A single assimilation system that updates the atmosphere, ocean and land together, so short and seasonal forecasts start from the same state.
field: climate
tags:
- coupled assimilation
- earth system
- ocean
- land surface
- seamless forecasting
difficulty: 82
benchmark: needed
status: open
reviewed: false
unlocks: Forecasts from days to months ahead could start from one consistent picture of the planet, instead of separate, mismatched starts.
target:
- metric: Atmosphere analysis error at held-out radiosondes, RMSE, vs the uncoupled analysis
  goal: ≤ 1.0×
- metric: Sea surface temperature analysis error at held-out drifting buoys, RMSE
  goal: ≤ 0.3 K
- metric: Forecast skill at a 30-day lead for near-surface temperature, held-out cases, anomaly correlation vs the uncoupled system, one 64-core CPU node
  goal: ≥ 1.0×
- metric: Wall time for one 6-hour coupled analysis cycle, 10 km global model, one 64-core CPU node
  goal: ≤ 1 hour
compute: Many CPU-node-months for development and testing. Operational cycles need a large cluster.
starting_points:
- name: ERA5
  url: https://cds.climate.copernicus.eu
  note: A reanalysis that is a common starting point for checking coupled analyses.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Weather forecasts start from the atmosphere, but the ocean and land hold much of the memory that matters for weeks and months. Sea surface temperature and soil moisture change slowly and shape the weather that follows. Most systems assimilate each component separately, so the start states do not agree at the boundary between them.

Coupled assimilation updates all components together, using observations that touch more than one, and it keeps the fluxes between them consistent. The cross-component errors are hard to estimate, and the components move at different speeds, with different observation types and time steps.

This problem asks for a coupled assimilation system that updates atmosphere, ocean and land together, gives analyses at least as good as the uncoupled ones, and improves forecasts at a month's lead time on held-out cases.

## Why it matters

Seasonal and sub-seasonal forecasts depend on the starting state of the ocean and the land. A coupled system gives one start for every forecast length, and removes the mismatch at the boundaries that current systems carry.

## The benchmark

Status: **needed**.

The reference is the uncoupled analysis and forecast from the same model, using the same observations. Held-out cases are chosen by the benchmark keepers, including the years not used in tuning, and a further set is generated after the code is frozen. The harness scores analyses against held-out radiosondes and drifting buoys, and forecasts against reanalysis.

The harness reports the analysis errors, the 30-day skill, and the wall time for one 6-hour cycle on one 64-core CPU node.

## What exists today

Some centres run coupled analyses for the ocean and atmosphere, and coupled ocean and atmosphere reanalyses are produced as research products. Many systems still assimilate components separately. Land and sea ice are often handled in simpler ways. A fully coupled assimilation with validated gains at month-long lead times is an open problem.

## Where to start

Start with a coupled model at coarse resolution, and assimilate sea surface temperature and atmosphere data together. Check the cross-component covariances on a few months. Add land and sea ice in stages. Compare the 30-day forecast skill against the uncoupled system on held-out cases. Keep the component systems available as baselines.

## What counts

Meeting all four targets is a full solution. A coupled system that improves the sea surface analysis but does not improve 30-day forecasts earns partial credit for the analysis targets.
