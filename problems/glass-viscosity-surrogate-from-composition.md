---
id: glass-viscosity-surrogate-from-composition
title: Surrogate model for the viscosity of glass melts
short: A fast model that predicts how thick a molten glass is at a given temperature, from its chemical composition.
field: materials
tags:
- glass
- viscosity
- surrogate-model
- melts
- oxide-glass
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Glass manufacturers could check the melting and forming temperatures of a new recipe on a computer, before a furnace trial.
target:
- metric: Viscosity at a given temperature for held-out oxide glass compositions, against measured viscosity from published studies
  goal: Error ≤ 0.1 in log₁₀ of viscosity
- metric: Temperature at which viscosity reaches a standard working value, against measured temperatures for held-out compositions
  goal: Error ≤ 10 K
- metric: Time to predict the viscosity curve for one composition, one laptop CPU
  goal: ≤ 1 second
compute: A laptop for prediction. Training uses a published dataset of measured viscosities and needs a small CPU job.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Glass is melted and shaped while it is a thick liquid. Its viscosity, which falls steeply as temperature rises, sets the melting and forming temperatures, and a small change in composition can move these by tens of degrees. Manufacturers measure viscosity for each recipe, which takes time and furnace capacity.

Several empirical models predict viscosity from composition, and they are used widely. They are fitted to particular glass families, and they can fail for compositions outside those families. A learned model trained on a broad set of measured viscosities could cover more recipes, if it is tested on families it did not see.

The ask is a surrogate that takes an oxide glass composition and returns the viscosity curve, tested on held-out families against measured values and on the working temperature that manufacturers use.

## Why it matters

Glass makers for containers, displays and fibre would use it on day one. They would enter a candidate recipe, read the working and melting temperatures, and decide which recipes to test in the furnace.

## The benchmark

Status: **needed**.

Reference data are measured viscosities of oxide glass melts from published compilations, with the method and the temperature range recorded. The benchmark keepers hold back a held-out set of glass families that is not released. The harness reports the viscosity error and the working temperature error on the held-out families, and times one prediction on a laptop CPU.

## What exists today

Empirical viscosity models, fitted to compositions of silicate glasses, are used widely in industry, and they are accurate for the families they were fitted to. Their errors grow for families outside the fit. Learned models have been published for some glass systems, but they are rarely open and are often tested on random splits.

## Where to start

Collect measured viscosity data for oxide glasses from published compilations, and split them by glass family. Fit a simple empirical model and a learned model on the training families, and compare them on the held-out families. Report errors at the working temperature separately. Keep the composition encoding as a plain list of oxide fractions, so that the model can be checked by hand.

## What counts

Meeting the target needs the viscosity error, the working temperature error and the timing together. Partial results are a model that beats a standard empirical model on held-out families, and a working temperature error within the limit for one family.
