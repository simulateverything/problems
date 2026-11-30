---
id: marine-cloud-breakup-predictor
title: Predicting when marine cloud decks break up
short: A tool that predicts when a flat deck of marine cloud breaks into scattered clouds, which changes how much sunlight the sea reflects.
field: climate
tags:
- stratocumulus
- cloud breakup
- marine clouds
- climate feedback
- prediction
difficulty: 88
benchmark: needed
status: open
reviewed: false
unlocks: Climate projections could say how much marine cloud is lost with warming, which is one of the largest unknowns in warming estimates.
target:
- metric: Breakup threshold, meaning the sea surface temperature at which the deck breaks, against large-eddy simulations on hidden cases (absolute error)
  goal: ≤ 1 K
- metric: Cloud fraction after 5 simulated days across a range of sea surface temperatures, against the reference (absolute error)
  goal: ≤ 10 percentage points
- metric: Cost per column, one 64-core CPU node, against the standard scheme
  goal: ≤ 2 times the standard cost
compute: Several GPU-months of large-eddy simulations for the references. Column tests need a few CPU-weeks.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Flat stratocumulus decks cover large areas of the subtropical oceans, and they reflect a lot of sunlight. As the sea warms or the air above becomes less stable, the deck can break into scattered cumulus. The break-up removes a large amount of reflected sunlight, so it feeds back on warming.

Climate models disagree on how much marine cloud they lose when the sea warms. The disagreement comes from how each model handles entrainment, turbulence and drizzle, all of which control the break-up. Large-eddy simulations capture these processes but are far too costly for a global projection.

This problem asks for a predictive tool for the break-up of marine cloud decks. It should match large-eddy simulations across sea surface temperatures and inversion strengths, and it should be cheap enough to run in each column of a climate model.

## Why it matters

Climate scientists would use it on day one to estimate how much cloud is lost in a warmer climate. It bears directly on the spread of projected warming, and on how much emissions cut is needed for a given temperature.

## The benchmark

Status: **needed**.

The reference is large-eddy simulations of marine cloud decks across a grid of sea surface temperatures, inversion strengths and subsidence rates. The benchmark keepers hold back a hidden grid of cases, generated after the tool is frozen. The harness reports the threshold error, the cloud fraction error on the hidden cases and the cost on one 64-core CPU node.

## What exists today

Large-eddy studies have mapped where decks break up for a range of conditions, and some climate models reproduce the trend. They disagree on the position of the threshold and on the cloud amount near it. Simple predictors based on the inversion strength work over limited ranges. A tool that works across all the main drivers is not established.

## Where to start

Map the break-up threshold in large-eddy runs over a small grid of sea surface temperatures and inversion strengths. Find which inputs, such as the inversion strength, the cloud top height and the drizzle rate, predict the threshold best. Build a predictor from those inputs, and test it on a held-back set of cases. Compare its output with an existing column scheme to see where the two differ.

## What counts

Meets the target if all three lines pass on hidden cases. Partial credit for a predictor that passes the threshold line for one ocean region, or one that predicts cloud fraction well away from the threshold but not near it.
