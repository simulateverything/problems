---
id: shattered-pellet-injection-fragment-model
title: Model of shattered pellet fragments for disruption mitigation
short: A model of how a frozen pellet breaks into fragments that fly into a fusion plasma, and how far they get before they are used up.
field: plasma
tags:
- disruption mitigation
- pellet
- ablation
- fragments
- plasma
difficulty: 44
benchmark: needed
status: open
reviewed: false
unlocks: Pellet injection plans could be checked for penetration and spread before any shot, for each machine and plasma state.
target:
- metric: Fragment penetration depth and ablation time vs measured values on held-out pellet experiments, relative error
  goal: ≤ 25 %
- metric: Radiated energy vs measured values, held-out discharges, absolute error
  goal: ≤ 0.15
- metric: Time per pellet scenario, one 64-core CPU node
  goal: ≤ 1 min
compute: A CPU node for the model. Reference data comes from public pellet experiments and from detailed ablation codes that run on a cluster.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A shattered pellet injector fires a frozen pellet of gas into a plasma, and the pellet breaks into fragments on its way in. The fragments melt and evaporate as they go, and the gas they release cools the plasma and spreads its energy over the vessel. The speed of the breakup and the depth of penetration set whether the disruption is softened in time.

The physics involves how the fragments heat and ablate in the plasma, how they spread, and how the released gas moves along the field lines. Each part is hard to predict. Detailed ablation codes capture them but are slow, and the simple formulas can miss the effect of a fast-moving plasma.

The problem asks for a model of the fragment cloud that predicts penetration and radiated energy, checked against pellet experiments on several devices.

## Why it matters

Disruption mitigation teams plan pellet injection for protecting the vessel. On day one, a team could check whether a planned pellet would reach the core in time to matter, and adjust its speed or size.

## The benchmark

Status: **needed**.

The reference is measured penetration and radiated energy from public pellet experiments, and ablation results from a detailed code for a set of pellet sizes and speeds. Held-out experiments are chosen before the model is built, and further cases are generated after the model is frozen. The harness reports the penetration, ablation and radiation errors on those cases, and times one scenario on one 64-core node.

## What exists today

Ablation models for single pellets are established and used in fuelling studies. Models for shattered pellets are used in mitigation planning and fit the measured penetration on several devices. Their accuracy depends on the fragment size distribution, which is hard to measure, and on the plasma conditions in the outer region.

## Where to start

Start with a single pellet ablation model, reproduce its penetration on a benchmark case, and then add the fragment spread. Use the measured fragment distribution where it exists. Compare the penetration on the held-out experiments before tuning anything. Report which fragment size assumptions the model depends on, and how sensitive the result is to them.

## What counts

A model that meets the penetration, radiation and timing targets on the held-out experiments meets the problem. Partial credit goes to a model that matches single pellet ablation only, or one that reproduces the penetration on one device.
