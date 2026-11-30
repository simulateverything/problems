---
id: gpu-city-epidemic-simulator
title: Fast agent-based epidemic simulator for a whole city
short: A simulator that follows every person in a city through an outbreak, fast enough to run many scenarios before a decision is due.
field: populations
tags:
- agent-based
- epidemiology
- gpu
- simulation
- public-health
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Health agencies could test school closures, vaccine rollouts and testing plans across thousands of runs in the days before a decision.
target:
- metric: 'Agreement with a reference agent-based model on the same synthetic city: share of daily case counts within 10% of the reference over the 90 simulated days, averaged over 100 random seeds, one H100 GPU for timing'
  goal: ≥ 95%
- metric: Wall time for one 90-day run of a 5-million-person synthetic city, one H100 GPU
  goal: ≤ 60 s
- metric: Licence of the code
  goal: OSI-approved, builds from source
compute: One GPU for development and timing, plus a multi-core CPU node to run the reference model on the same test cities. Most of the work is engineering and testing rather than large runs.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

An agent-based model is a simulation in which each person, or household, or animal, is represented separately. Each one has an age, a home, a workplace, a daily routine and a disease state that changes as they meet other people. Such models are the main tool for asking questions like: what happens to hospital admissions if schools close for two weeks? The answers depend on details that a simpler model averages away.

The hard part is speed. A city of several million people means billions of contacts over a simulated season, and a planner may need dozens of scenarios with uncertainty ranges in a single afternoon. Existing simulators are accurate but slow on ordinary hardware, which forces teams to pick fewer scenarios or coarser populations.

The problem asks for a simulator that is as faithful as a reference agent-based model and much faster. It should run on synthetic cities, support interventions such as masks, testing and vaccination, and keep its results within a small tolerance of the reference on the same inputs.

## Why it matters

Public health modellers and emergency planners use these simulators to compare response options. On day one, a planner would run a grid of school closure and testing policies across many random seeds, then compare peak hospital load across the grid before a briefing. A faster simulator means more scenarios fit into the window before the decision.

## The benchmark

Status: **needed**.

The reference is an established agent-based model run on synthetic cities built from census-style population tables, so no personal data is needed. The benchmark fixes about 20 city and intervention scenarios, using a held-out list of random seeds that the benchmark keepers keep until the code is frozen. Entrants must match the reference's daily case and hospital counts on those scenarios. The harness reports agreement, run time on one H100 GPU, and run time on a 64-core CPU node.

## What exists today

Several open agent-based epidemic codes exist and are used in policy work, and some are being moved onto GPUs. Their main limit is run time: a single large-city scenario can take a long time on ordinary hardware, which limits how many scenarios teams can explore. Few codes have been checked systematically against one another on identical inputs, so it is hard to know how much a speed-up costs in accuracy.

## Where to start

Begin by picking one existing agent-based model and reproducing its output on a small synthetic town, so you have a trusted reference. Then profile it. Most of the time usually goes to the contact step, so a GPU version that groups people by location and processes contacts in batches is a natural first target. Test each change against the reference on the small town before scaling up. Add interventions one at a time. Keep a regression suite that compares daily counts across many seeds, since a bug that shifts outbreak timing by a few days can pass a single-seed check.

## What counts

Meeting the speed line and the accuracy line together earns full credit. Partial credit goes to a faster version that matches the reference on a smaller city, or to a faithful port that runs on a GPU but misses the speed line.
