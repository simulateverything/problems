---
id: closed-loop-generate-check-retrain-workflow
title: Closed-loop generate, check and retrain workflow for new crystals
short: A workflow that proposes new crystals, checks them with a reference calculation, and retrains the model on the results, so that each round of checks makes the next round of proposals better.
field: materials
tags:
- active-learning
- generative-models
- closed-loop
- density-functional-theory
- materials-design
difficulty: 50
benchmark: needed
status: open
reviewed: false
unlocks: A lab with a fixed compute budget could find stable new crystals faster, because each check is used to steer the next round of proposals.
target:
- metric: Stable new crystals found per 1000 reference calculations, against a random-sampling baseline with the same budget
  goal: At least 3 times the baseline
- metric: Stability of the final proposals against a trusted reference energy method, on a held-out set
  goal: ≥ 60 % stable
- metric: Wall time for one round of 100 proposals, one H100 GPU for sampling plus a 64-core CPU node for reference calculations
  goal: ≤ 24 hours
compute: A GPU for sampling and retraining, and a CPU cluster for reference calculations. Reference calculations take most of the budget.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: An open plane-wave code that can serve as the reference calculation in each round.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Generative models propose crystals, but their proposals still need a reference calculation, which is costly. A common approach is to generate many candidates and check each one, which wastes most of the budget on unstable or duplicate structures. A better route uses each check to guide the next round of proposals.

This is a closed loop: a model proposes structures, a trusted calculation checks a few, and the model is retrained on the results. Each step has pitfalls. The model can collapse onto a small set of structures, and the checks can be spent on near-duplicates. The loop must keep diversity and report its budget honestly.

The ask is a workflow that runs this loop on a fixed reference budget, finds more stable new crystals than random sampling, and reports the results on a held-out set of proposals with the budget used.

## Why it matters

Groups that have a fixed budget of reference calculations would use it on day one. They would start the loop on their chemistry of interest, check the proposals each round, and send the stable, new ones to a more detailed study.

## The benchmark

Status: **needed**.

Reference data are energies from a trusted electronic structure method on the proposed structures, computed under the same settings for the loop and for the random baseline. The benchmark keepers hold back a held-out set of proposals from a chemistry family, with their reference energies, which is not released. The harness reports the stable new crystals per 1000 reference calculations, the stability of the final proposals, and the run time for one round on the stated hardware.

## What exists today

Active learning has been used for crystal structure search and for interatomic potentials, and a few studies have combined generative models with reference checks. These studies use different budgets and reference methods, so their gains are hard to compare. No open workflow is known to me that runs the full loop with a fixed budget and reports its gains against a random baseline on a held-out set.

## Where to start

Set a fixed budget of reference calculations for one chemistry, and run a random-sampling baseline first. Start the loop with an open generative model, and retrain it each round on the checked structures. Keep a diversity penalty so that the proposals do not collapse. Compare the stable new crystals per calculation with the baseline on a held-out chemistry, and report the budget used in every round.

## What counts

Meeting the target needs the gain over the random baseline, the stability fraction and the run time together. Partial results are a loop that beats the random baseline on one chemistry at a fixed budget, and a diversity check that keeps the proposals spread out.
