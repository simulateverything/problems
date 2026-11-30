---
id: ts-initial-guesses-learned-model
title: Learned transition-state guesses for organic reactions
short: A model that proposes likely transition-state shapes for a reaction, so that a search starts close to the answer and needs fewer quantum calculations.
field: chemistry
tags:
- transition states
- machine learning
- reaction pathways
- organic reactions
- initial guess
difficulty: 40
benchmark: needed
status: open
reviewed: false
unlocks: Barrier heights for new organic reactions could be found after a few quantum calculations instead of dozens, speeding up mechanism studies.
target:
- metric: Fraction of held-out reactions for which the proposed guess converges to a transition state of the correct connectivity within 30 quantum calculations
  goal: ≥ 80% of reactions
- metric: Mean absolute error in barrier heights for the located transition states versus CCSD(T) or high-level reference barriers, held-out reactions
  goal: ≤ 2 kcal/mol
- metric: Average number of quantum calculations per located transition state, held-out reactions
  goal: ≤ 30
compute: A few CPU-months to generate reference transition states and a few GPU-weeks to train the guess model. Quantum calculations for the search dominate the cost.
starting_points:
- name: ASE
  url: https://gitlab.com/ase/ase
  note: Open Python library with transition state and path tools that a learned guess can feed into.
- name: xtb
  url: https://github.com/grimme-lab/xtb
  note: Open semi-empirical code that can give cheap intermediate structures during the search.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Finding a transition state, the highest point on the least-energy route between a reactant and a product, needs a starting structure close to it. A poor starting guess can send the search to the wrong saddle point or cost many quantum calculations. Chemists often build guesses by hand from chemical intuition, which does not scale to new reactions.

The problem is to build a learned model that takes reactant and product structures and proposes transition-state guesses that a quantum search can refine. The guesses must lead to the correct transition state for held-out reactions, and the model must not depend on the reactions used in its training.

A reliable guess generator would make barrier calculations for new organic reactions routine.

## Why it matters

Mechanistic and process chemists compare candidate pathways before they run experiments. On day one, a team could compare two possible routes for a synthetic step and see which barrier is lower, without spending weeks on manual guesses.

## The benchmark

Status: **needed**.

Reference transition states and barriers come from high-level calculations on a set of organic reactions, generated before the model is frozen. A held-out set of reactions is chosen once by the benchmark keepers and kept out of training. The harness counts how many reactions converge to the correct transition state within the quantum calculation budget, and reports barrier errors on those reactions.

## What exists today

Automated search methods that use interpolation between reactant and product are common, and they often need many quantum calculations to find the right saddle point. Learned guess models exist for some reaction classes, with success rates that drop for reactions unlike the training set. Manual guessing remains common.

## Where to start

Start with a small reaction class that has a published set of transition states. Train a model that maps reactant and product geometries to a transition-state guess, and measure the success rate on held-out reactions of the same class. Then test on a different class. Use the quantum calculations as the final check on each guess, and count them carefully.

## What counts

A submission meets the target if at least 80% of held-out reactions reach the correct transition state within 30 quantum calculations on average, with barrier errors at or below 2 kcal/mol. Partial credit goes to a guess model that works for one reaction class and to a clear count of quantum calculations per reaction.
