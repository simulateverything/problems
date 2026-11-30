---
id: autoignition-knock-prediction-engine-les
title: Knock prediction in spark-ignition engines from reduced chemistry
short: A way to predict engine knock, the uncontrolled ignition that damages engines, using simulations cheap enough for design work.
field: fluids
tags:
- engine-knock
- autoignition
- spark-ignition
- reduced-chemistry
- combustion
difficulty: 64
benchmark: needed
status: open
reviewed: false
unlocks: Engine designers could find the compression ratio, fuel blend and spark timing that avoid knock before building a prototype engine.
target:
- metric: Knock onset crank angle error vs measured engine data, held-out operating points
  goal: within 2° crank angle
- metric: Ignition delay error vs a detailed mechanism, 700 K to 1000 K, 20 to 80 bar, held-out conditions
  goal: ≤ 10%
- metric: Wall time for one engine cycle at 1 million cells, one 256-core CPU cluster
  goal: ≤ 12 h
compute: Development needs reference chemistry runs and a few dozen engine cycles on a modest cluster.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Knock is the spontaneous ignition of the unburned end gas in a spark-ignition engine, ahead of the flame front. It makes a pressure spike that can damage pistons and bearings. Whether it happens depends on the chemistry of the fuel and on the temperature and pressure history of the end gas. Turbulence and heat transfer add cycle-to-cycle variation. Detailed chemistry is too costly to run in every cell of an engine simulation, so engineers use simplified knock indices that are often wrong for new fuels.

The problem asks for a knock prediction method, based on reduced chemistry and a description of end-gas autoignition, that gives knock onset timing for held-out operating points and fuel blends.

## Why it matters

Engine calibration and design teams at vehicle and engine makers. On day one they would test spark timing and compression ratio choices, and select the design with the best efficiency that stays clear of knock.

## The benchmark

Status: **needed**.

Reference data come from measured knock onset in single-cylinder engine tests published in the open literature, and from detailed-chemistry ignition delays computed with a reference code. Held-out part: fuel blends and operating points not used for calibration, chosen and frozen before testing. Reference hardware is a 256-core CPU cluster for the engine cases. The harness reports onset timing error on held-out points and ignition delay error on the chemistry test set.

## What exists today

Knock indices, such as octane-based correlations and autoignition integral models, are used in industry for quick estimates. Detailed engine simulations with full chemistry exist in research codes and reproduce knock in some cases. Knock onset is still predicted with errors of several crank angle degrees for new fuels, and models tuned on one engine often fail on another.

## Where to start

Start with ignition delay curves for a single primary reference fuel from a detailed mechanism, computed with Cantera. Fit a reduced mechanism or a correlation to these curves, and check it on conditions outside the fit. Then take a simple end-gas pressure and temperature history from a published engine test, and compute the knock integral. Compare the predicted onset with the measured one. Add turbulence and heat transfer effects only after the simple version matches the chemistry test set.

## What counts

Meeting all three targets earns full credit. A method that matches the ignition delay target and gets knock onset within 2° for one held-out engine earns partial credit.
