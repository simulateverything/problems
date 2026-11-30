---
id: ts-search-quantum-call-budget-scheduler
title: Budget-aware scheduler for transition-state searches
short: A way to decide which expensive quantum calculations to run next in a transition-state search, so that a fixed budget finds as many barriers as possible.
field: chemistry
tags:
- transition states
- scheduling
- quantum budget
- reaction pathways
- efficiency
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Labs with a fixed compute budget could map more barriers per week, since the search would spend its quantum calls where they help most.
target:
- metric: Number of held-out reactions for which the correct transition state is found within a fixed budget of 50 quantum calls per reaction, compared with a standard fixed-order search
  goal: ≥ 20% more reactions found
- metric: Mean absolute error in barrier heights for the reactions found, versus high-level reference barriers, held-out set
  goal: ≤ 2 kcal/mol
- metric: Overhead of the scheduler relative to the quantum calculations, one 8-core CPU node
  goal: ≤ 2% of total wall time
compute: A few CPU-weeks to implement the scheduler and test it on reaction sets. Quantum calculations dominate the cost.
starting_points:
- name: ASE
  url: https://gitlab.com/ase/ase
  note: Open Python library with transition state tools that a scheduler could be built around.
- name: xtb
  url: https://github.com/grimme-lab/xtb
  note: Open semi-empirical code for cheap pre-screening of candidate searches.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A transition-state search can run many quantum calculations on each reaction, and the number of calls is the main cost of a barrier study. Most searches follow a fixed order of steps, so they spend the same budget on easy and hard reactions alike, and they often stop before the right saddle point is found.

The problem is to build a scheduler that chooses the next calculation in a transition-state search based on what has already been learned, such as the size of the forces and the progress toward a saddle point. It must find more correct barriers than a fixed-order search with the same budget, and it must not add much overhead.

A better scheduler would let a lab map more barriers for the same compute spend.

## Why it matters

Groups building barrier databases for kinetics or machine learning training need many barriers for a fixed budget. On day one, a team with two weeks of cluster time could find barriers for twice as many reactions, and so cover more of their reaction class.

## The benchmark

Status: **needed**.

The benchmark is a set of reactions with reference transition states and barriers from high-level calculations, collected before the scheduler is frozen. A held-out set of reactions is chosen once by the benchmark keepers and not used in tuning. The harness counts how many reactions find the correct saddle point within 50 quantum calls each, compares with a fixed-order baseline, and measures the scheduler's overhead on one 8-core node.

## What exists today

Transition-state searches usually follow fixed rules, such as a fixed number of steps before a refinement. Adaptive methods exist in a few codes but are rarely compared on a common budget. The cost of a search is usually reported as a total, not as a function of the budget.

## Where to start

Run a standard transition-state search on a set of reactions and record the calls and outcomes for each step. Find which early signals, such as force size or the curvature of the path, predict success. Build a simple rule that stops or switches methods based on those signals, and compare the number of barriers found with the fixed-order baseline on a held-out set.

## What counts

A submission meets the target if the scheduler finds at least 20% more correct transition states than the baseline within 50 quantum calls per reaction, with barrier errors at or below 2 kcal/mol and overhead at or below 2%. Partial credit goes to a scheduler that beats the baseline on one reaction class and to a full log of calls per reaction.
