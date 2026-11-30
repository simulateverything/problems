---
id: detachment-onset-fast-edge-model
title: Fast edge model of divertor detachment onset
short: A quick model that predicts when the heat on a fusion reactor's divertor plate drops suddenly, a state called detachment, which protects the plate.
field: plasma
tags:
- detachment
- divertor
- edge plasma
- reduced model
- radiation
difficulty: 58
benchmark: needed
status: open
reviewed: false
unlocks: Operators and designers could find the seeding and fueling levels that keep the divertor detached, before testing them on the machine.
target:
- metric: Upstream density at detachment onset vs SOLPS-ITER on held-out divertor geometries, relative error
  goal: ≤ 15 %
- metric: Classification of attached or detached state vs the reference code on held-out cases, fraction correct
  goal: ≥ 90 %
- metric: Time per operating point, one 64-core CPU node
  goal: ≤ 1 min
compute: Edge code runs on a cluster to build the reference set, plus a few CPU hours for the model.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

When the plasma density at the divertor rises or enough impurities are present, the heat reaching the plate can drop sharply. The plasma cools and the ions recombine before reaching the plate, a state called detachment. It protects the plate, but the transition is sudden and can be hard to control. Designers want to know in advance where it will happen.

To find the threshold, edge codes must be run at many fueling and seeding levels, and each run takes hours. The transition depends on the balance between heat, particle losses and radiation, and the simple rules that predict it are fitted to few machines.

The problem asks for a fast model that predicts the detachment onset and the attached or detached state, and matches a reference edge code on held-out divertor geometries.

## Why it matters

Operators and divertor designers aim to keep the plate in the detached state while the core stays hot. On day one, a team could map the operating window for a new design and pick settings to test first.

## The benchmark

Status: **needed**.

The reference is SOLPS-ITER runs across fueling and seeding levels for a set of divertor geometries, with onset points and attached or detached labels. The held-out geometries are generated after the model is frozen. The harness reports the onset density error and the classification accuracy, and times one operating point on one 64-core CPU node.

## What exists today

Simple detachment criteria based on power and density balance are used in design. Edge codes give the onset and the full transition, but each run is costly. Reduced models are fitted to a small number of devices and are not tested widely on held-out geometries. Their accuracy near the transition is the weakest part.

## Where to start

Start with a simple power and density balance criterion and check it on the reference set. Find the geometries where it fails and look for a missing term, such as the impurity radiation or the neutral pressure near the plate. Fit the extra term on part of the set and keep the rest for testing. Report the onset errors separately from the classification errors, since they can differ.

## What counts

A model that meets the onset, classification and timing targets on the held-out geometries meets the problem. Partial credit goes to a model that places the onset correctly on the reference set but not on held-out geometries, or one that classifies the state well but does not give the onset density.
