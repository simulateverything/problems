---
id: learned-gravity-wave-drag-coupled-model
title: A learned gravity wave drag scheme that stays stable when coupled
short: A trained replacement for the gravity wave drag recipe in a climate model, which must stay accurate and stable inside the running model.
field: climate
tags:
- gravity waves
- parameterization
- machine learning
- stability
- climate model
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Climate models could get a better stratosphere and polar winter circulation from a learned scheme, trained on high-resolution runs.
target:
- metric: Zonal mean zonal wind in the stratosphere vs a high-resolution reference, RMSE, 10 to 60 km altitude
  goal: ≤ the current scheme's RMSE
- metric: Coupled run in the host model, years completed with no crash and no drift in global mean temperature
  goal: ≥ 20 simulated years, drift ≤ 0.05 K per decade
- metric: Extra cost per simulated year vs the current scheme, one 64-core CPU node
  goal: ≤ 10% extra
compute: Training on high-resolution reference runs, a few GPU-days. Coupled tests in the host model need a CPU cluster.
starting_points:
- name: CESM
  url: https://github.com/ESCOMP/CESM
  note: A widely used climate model with a gravity wave drag scheme, a host for coupled tests.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Gravity waves are waves in the air that are launched by mountains, storms and jets. They carry momentum upward, and when they break in the middle atmosphere they push the winds, which drives much of the circulation there. Their small scales are too fine for climate models to resolve, so the effect is represented by a parameterization.

The current schemes use simple formulas with tuned constants. They reproduce the mean winds, but the details of the stratosphere, and the timing of the polar winter, are often wrong. A trained scheme could learn the drag from high-resolution runs, but offline accuracy does not guarantee stability once coupled to the rest of the model.

This problem asks for a learned gravity wave drag scheme that is more accurate than the current scheme and runs stably in a coupled climate model.

## Why it matters

The polar vortex and stratospheric winds affect winter weather and the storm tracks below. Better gravity wave drag would improve seasonal forecasts and climate projections of these features.

## The benchmark

Status: **needed**.

The reference is a set of high-resolution simulations that resolve a large share of the gravity waves, with the drag diagnosed from them. Held-out periods are kept back by the benchmark keepers, and a further set of coupled runs is generated after the code is frozen. The learned scheme is compared with the current scheme on the same host model.

The harness reports the stratospheric wind error, the number of coupled years run without crash or drift, and the extra cost per simulated year on one 64-core CPU node.

## What exists today

Climate models use parameterizations based on wave launch rules and simple breaking criteria. They have been tuned for decades. Learned gravity wave schemes have been trained offline, and some have shown gains in tests. Few have been shown to stay stable and accurate in long coupled runs, and the link between the offline errors and the coupled behaviour is still poorly understood.

## Where to start

Diagnose the resolved and parameterized drag from a high-resolution run, and check that the budget closes. Train a small network offline on the parameterized part. Test the offline drag in the host model for a few months, looking at winds. Then run a coupled test, and watch for drift in the first years. Keep the current scheme as the baseline in every test.

## What counts

Meeting all three targets is a full solution. A scheme that improves the stratospheric winds but drifts in the coupled run earns partial credit for the accuracy target only.
