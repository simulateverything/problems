---
id: reactive-sputtering-hysteresis-model
title: Model of target poisoning hysteresis in reactive sputtering
short: A model that predicts the sudden jumps in deposition rate that happen when a reactive gas is added during sputtering, so that good process settings can be found without trial runs.
field: materials
tags:
- reactive-sputtering
- hysteresis
- target-poisoning
- process-control
- thin-films
difficulty: 26
benchmark: needed
status: open
reviewed: false
unlocks: Process engineers could find the gas flow for a stoichiometric oxide or nitride from a model, instead of a long series of trial runs that drift as the target changes.
target:
- metric: Transition gas flow in the hysteresis loop, against measured loops on three target materials
  goal: Within 10 %
- metric: Time for a full hysteresis sweep, one laptop CPU
  goal: ≤ 1 minute
- metric: Film stoichiometry at a chosen gas flow, against X-ray photoelectron spectroscopy measurements
  goal: Error ≤ 2 atomic %
compute: A laptop is enough. The model is a small set of balance equations solved over a flow sweep, with a few fitted constants per target.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In reactive sputtering, a gas such as oxygen or nitrogen is fed into the chamber with an argon sputtering gas. The gas reacts with the metal target and forms a compound layer on its surface. Once the layer covers the target, the sputter rate drops sharply, and the process jumps between two states as the gas flow changes. That jump makes it hard to deposit a film with the right composition at a steady rate.

Global balance models of gas and surface coverage describe the loop well, but they need fitting for each target and chamber. Users would like a model that predicts the loop and the stoichiometry for a new target before the first run.

The ask is a model that takes a target material, a chamber and a gas, and returns the hysteresis loop and the film stoichiometry at each flow.

## Why it matters

Thin film engineers who make oxide and nitride coatings would use it on day one. They would choose a gas flow that sits on the stable side of the loop, and set the process before a production run.

## The benchmark

Status: **needed**.

Reference data are measured hysteresis loops and film compositions from published reactive sputtering studies on three target materials, with chamber details. The benchmark keepers hold back one held-out target material and one held-out chamber that are not released.

The harness reports the transition flow error, the sweep time on one laptop CPU, and the stoichiometry error at the chosen flow.

## What exists today

Global balance models in the style of reactive sputtering theory are widely used and fit well once tuned for a target and chamber, but the tuning must be redone for each setup. Some commercial process control systems include such models, but they are closed. No open tool is known to me that predicts the loop for a new target without fitting.

## Where to start

Write the balance equations for gas uptake and target coverage, using published pumping speeds and sputter yields for the target as inputs. Solve the loop with a flow sweep, and check the transition flow on one published loop. Then fit a single sputter yield ratio for a second target, and test on the third. Report which inputs can be measured and which must be fitted.

## What counts

Meeting the target needs the transition flow, the sweep time and the stoichiometry together. Partial results are a loop that matches one target within 10 %, and a stoichiometry prediction that passes the XPS check at one flow.
