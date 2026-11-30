---
id: neutronics-surrogate-power-map
title: A neural surrogate for reactor core power maps
short: A learned model that predicts the power in each fuel assembly of a reactor core from its layout, faster than a full neutronics run.
field: nuclear
tags:
- surrogate
- machine-learning
- reactor-core
- power-distribution
- neutronics
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Design teams could screen thousands of core layouts for power peaks in a short session, and send only the promising ones to full neutronics runs.
target:
- metric: Assembly power vs a reference neutronics code on 500 blind core layouts, mean relative error
  goal: ≤ 2 %
- metric: Peak assembly power vs reference on the same layouts, maximum relative error
  goal: ≤ 5 %
- metric: Evaluation time for 10⁴ core layouts, one 8-core laptop CPU
  goal: ≤ 60 s
- metric: 'Uncertainty: fraction of blind assembly powers inside the emitted 95 % interval'
  goal: ≥ 93 % and ≤ 97 %
compute: Training on a few thousand full neutronics solves, a few GPU-hours. Evaluation on a laptop.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A neutronics solve gives the power in each assembly of a core, but a single solve can take hours. Design teams often need to compare thousands of layouts. A surrogate learns the mapping from layout to power from examples, and then gives an answer in microseconds. Surrogates are only useful if they are checked on layouts they never saw, and if they say how wrong they might be. The ask is an open surrogate that is trained on full solves, tested on blind layouts, and gives calibrated intervals on the power. It should flag layouts that lie outside its training range, so that the user knows when to run a full solve.

## Why it matters

Core designers screen many layouts for power peaks before a full analysis. On day one, a designer runs the surrogate on a list of candidate layouts and sends the few with the highest predicted peaks to a full neutronics run.

## The benchmark

Status: **needed**.

Reference values come from full neutronics solves of core layouts, generated with a reference code. Five hundred layouts form a blind set kept by benchmark keepers, and the author never sees their reference powers. The harness compares assembly powers and peaks on that set, checks interval coverage, and times 10⁴ evaluations on an 8-core laptop CPU.

## What exists today

Surrogates for core power distributions appear in research papers, and several design teams use simple fitted models. Their accuracy far from the training layouts is rarely tested. Few are released as open, versioned tools with calibrated intervals and out-of-range flags.

## Where to start

Generate 300 full solves on a space-filling design over the layouts, and train a small neural network on the assembly powers. Test its error on 50 fresh layouts. Add an ensemble for the intervals and check their coverage. Add a distance check that flags layouts far from the training set.

## What counts

Meeting the target means passing all four lines on the blind layouts. Partial credit goes to a surrogate that meets the mean error line on fresh layouts inside its training range, with a working out-of-range flag.
