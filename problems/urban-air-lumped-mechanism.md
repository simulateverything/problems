---
id: urban-air-lumped-mechanism
title: Lumped chemical mechanisms for urban air-quality models
short: Groups the many organic compounds in city air into a short list of representative species, so that air-quality models stay fast without losing their ozone predictions.
field: chemistry
tags:
- atmospheric-chemistry
- lumping
- air-quality
- ozone
- reduction
difficulty: 36
benchmark: needed
status: open
reviewed: false
unlocks: Regional air-quality forecasts could include a fuller picture of organic emissions, at a cost that fits operational runs.
target:
- metric: Mean absolute error of ozone concentration vs the full mechanism in held-out urban scenarios
  goal: ≤ 5%
- metric: Mean absolute error of simulated ozone vs measured values in held-out chamber experiments
  goal: ≤ 15%
- metric: Number of chemical species in the lumped mechanism vs the full mechanism, same scenarios
  goal: ≤ 1/5 of the full species count
compute: Lumping needs runs of the full mechanism over a set of scenarios, then runs of the lumped mechanism for checking. The lumping step itself takes hours on a CPU node.
starting_points:
- name: Cantera
  url: https://github.com/Cantera/cantera
  note: Open-source kinetics toolkit that can run the full and lumped mechanisms for comparison.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

City air contains thousands of organic compounds, and each one takes part in ozone formation. Air-quality models cannot carry them all, so they group similar compounds into a few representative species. The grouping is often done by hand and tested on a few scenarios only.

A poor grouping can change ozone by a large amount in a scenario the grouping did not consider, and the model then gives a wrong answer for a new city or season.

The task is to build a lumping method with a stated error that matches the full chemistry for ozone, tested on urban scenarios and chamber experiments held out from the grouping rules.

## Why it matters

Air-quality agencies and regional modellers would use it on day one to make a model fit their computing budget. Policy teams would use the ozone results to judge which emissions matter.

## The benchmark

Status: **needed**.

Reference data are ozone predictions from the full mechanism in urban scenarios, and measured ozone from published smog-chamber experiments. The benchmark keepers hold out scenarios and chamber runs not used in the grouping rules. The harness reports ozone errors and species counts on the stated CPU node.

## What exists today

Lumped mechanisms are standard in regional air-quality models, and they are built with a range of methods. They are accurate in the scenarios they were built for, and errors grow for new emission mixes. Few are tested across held-out scenarios with a stated error.

## Where to start

Start with a small set of urban emission scenarios and a full mechanism for them. Group compounds by their reactivity with the main oxidants. Compare ozone with the full mechanism. Then test the grouping on scenarios held out from the design, and on chamber data. Report the scenarios where the grouping fails.

## What counts

Meets the target if the ozone and species lines hold on held-out scenarios and chamber data. Partial credit goes to a grouping that meets the ozone line for one class of emissions, with the class named.
