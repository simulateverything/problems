---
id: metallic-glass-forming-ability-predictor
title: Predictor for the glass-forming ability of metal alloys
short: A model that estimates from an alloy's composition how easily the alloy can be cooled into a glass, rather than forming crystals.
field: materials
tags:
- metallic-glass
- glass-forming-ability
- machine-learning
- alloys
- composition
difficulty: 60
benchmark: needed
status: open
reviewed: false
unlocks: Alloy designers could pick compositions that are likely to form bulk metallic glasses, and skip the many that will crystallise on cooling.
target:
- metric: Classification of held-out alloys as glass-forming or not, against measured critical cooling rates from published studies
  goal: Accuracy ≥ 85 %
- metric: Ranking of held-out alloys by critical casting thickness, against measured values
  goal: Spearman ≥ 0.7
- metric: Time to score 10⁶ alloy compositions, one laptop CPU
  goal: ≤ 5 minutes
compute: A laptop for scoring. Training is a small job, but the data come from a literature survey that is a large manual effort.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A metallic glass is a metal whose atoms are frozen in a disordered arrangement, which gives it high strength and elastic limit. To make one, the liquid must be cooled faster than it can crystallise. Some alloys do this easily, and others crystallise even at very fast cooling. Which alloys form glasses is hard to predict, and many searches have relied on trial and error.

Simple rules based on atomic size and mixing enthalpy capture some trends, but they miss exceptions. A learned model could use composition features and the measured critical cooling rates from published studies, but the data are scattered, with different methods and sample sizes.

The ask is a model that takes a metal alloy composition and returns how likely it is to form a glass, with a ranking by critical casting thickness, tested on held-out alloy families.

## Why it matters

Alloy developers making structural and sensor metallic glasses would use it on day one. They would score their candidate compositions, and choose the few to melt and test for glass formation.

## The benchmark

Status: **needed**.

Reference data are measured critical cooling rates and critical casting thicknesses from published studies of metallic glass alloys, with the measurement method recorded. The benchmark keepers hold back a held-out set of alloy families, which is not released, and test the model only on those families. The harness reports the classification accuracy and the ranking score on the held-out families, and times scoring on one laptop CPU.

## What exists today

Empirical rules based on atomic size mismatch, mixing enthalpy and the liquid temperature have been used for decades, and they capture many trends. Machine-learned models have been trained on compiled data, but many report random splits, which test close neighbours of the training data. No open model is known to me that is tested on held-out alloy families with a clear statement of the measurement scatter.

## Where to start

Compile a table of measured critical cooling rates or thicknesses from published studies, with the measurement method. Compute the empirical rule features for each alloy, and train a simple classifier on them. Test on held-out families rather than random splits. Report the errors for each family, and show how much of the error is just the scatter between measurements of the same alloy.

## What counts

Meeting the target needs the classification accuracy, the ranking score and the scoring time together. Partial results are a model that beats the empirical rules on held-out families, and a ranking that is correct on one family.
