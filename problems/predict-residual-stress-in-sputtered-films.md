---
id: predict-residual-stress-in-sputtered-films
title: Predicting residual stress in sputtered films from process settings
short: A model that estimates the internal push or pull a thin metal coating locks in during deposition, using only the process settings.
field: materials
tags:
- thin-films
- residual-stress
- sputtering
- machine-learning
- coatings
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Coating teams could find a recipe that avoids curling and cracking before running a single wafer, which cuts months of trial runs.
target:
- metric: Sign of film stress (compressive or tensile) from wafer curvature, against measurements on held-out metal films
  goal: Correct in ≥ 90 % of cases
- metric: Magnitude of stress against measured values on the same held-out films
  goal: Within 25 %
- metric: Rank correlation with a measured series of gas pressures for one material
  goal: Spearman ≥ 0.8
- metric: Time to predict one recipe, one 16-core CPU node
  goal: ≤ 1 minute
compute: Training data come from published and lab-measured stress series, plus physics-based growth runs. Once trained, a prediction should be cheap.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Residual stress is the force locked inside a thin film after it is grown. It can make a coated wafer bow, peel or crack. In sputtered metal films, atoms packed in during growth tend to push (compressive stress), while grains pulling together as they grow tend to pull (tensile stress). The balance shifts with gas pressure, substrate bias and temperature, and the shift differs from one metal to another.

Physics-based growth models capture some of this, but they need many material constants and often get the sign wrong. Engineers usually fix the stress by changing one setting at a time, which takes many wafers.

The task is a tool that takes a deposition recipe and returns the stress with its sign. It must be honest on metals it was not tuned for, and it should say when it is uncertain. A learned model is acceptable if it is trained on physical quantities and tested on held-out materials.

## Why it matters

Coating and MEMS engineers would use it on day one. They would enter a planned recipe, check whether the predicted stress is within the limit for their part, and change the gas pressure or bias before a costly run.

## The benchmark

Status: **needed**.

Reference data come from published wafer-curvature measurements of sputtered metal films and from in-house series from public papers, with the source of each value recorded. The benchmark keepers hold back at least one held-out material family, such as a refractory metal, and do not release its recipes.

The harness reports the sign accuracy, the magnitude error and the rank correlation for pressure series. Timing runs on one 16-core CPU node.

## What exists today

Simple empirical rules, such as stress rising with gas pressure, describe trends in one material. Physics-based growth models can give stress, but their output depends strongly on material constants that must be fitted for each metal. No open tool is known to me that predicts both sign and magnitude across several metal families and keeps its error honest on held-out ones.

## Where to start

Collect measured stress series for several sputtered metals from published sources and record the recipe for each. Build a baseline with a simple model that uses gas pressure, bias and temperature as inputs and the stress as output. Then add a physics feature, such as an adatom packing estimate from the growth model, and test it on a held-out material. Report uncertainty for each prediction, and show the errors for each material separately.

## What counts

Meeting the target needs the sign accuracy, the magnitude error, and the trend test on held-out metals. Partial credit goes to a model that gets the sign right for two or more held-out families, and to a honest uncertainty estimate on each prediction.
