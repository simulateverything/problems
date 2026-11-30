---
id: stellarator-coil-force-stress-model
title: Fast stress model for stellarator coil packs
short: A fast model that predicts the mechanical forces and stresses in stellarator coils, so designs can be checked for structural safety early.
field: plasma
tags:
- coil mechanics
- stress analysis
- stellarator
- magnets
- finite element
difficulty: 35
benchmark: needed
status: open
reviewed: false
unlocks: Coil designs could be screened for structural safety in the same loop that checks the field, so mechanical problems are found early.
target:
- metric: Peak stress and inter-coil force vs a full finite-element reference, benchmark coil packs
  goal: Within 5%
- metric: Wall time per coil pack, one 8-core CPU node
  goal: ≤ 1 min
- metric: Runs the benchmark mesh and load cases from the shared format, pass/fail
  goal: All benchmark cases run
compute: A full finite-element run on a coil pack takes an hour or more on a CPU node. The target model should give answers in about a minute on a small node.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A stellarator coil carries a large current in a strong magnetic field, and the coils push and pull on each other. The forces are large and spread across a complex, twisted shape. If the structure is not designed for them, the coils can deform or fail under load.

The reference method is a finite-element analysis of the whole coil pack. It is accurate but costly, and each change to the coil shape needs a new analysis. Designers need a rough answer quickly for many shapes, and then a careful one for the final few.

This problem asks for a fast model that predicts peak stress and inter-coil forces for a coil pack, accurate enough to pass a design check, and fast enough to run inside the coil optimization.

## Why it matters

Stellarator designers must show that each coil design can carry its own forces. On day one, a team would run the model on each candidate coil pack and flag the shapes with high stress before they reach a full analysis.

## The benchmark

Status: **needed**.

Reference data are finite-element results for a public set of coil packs with defined geometry, materials and load cases. A held-out set of coil packs is generated with a fixed seed after the model is frozen, and each is checked against a full finite-element run with the same mesh. The set includes packs with sharp bends, where simple models fail.

The harness reports stress and force error and wall time on one 8-core CPU node.

## What exists today

Finite-element codes handle coil packs accurately, and designers use them for final checks. Beam-based and simplified models are fast, but they miss local stress near bends and joints. Honest status: accurate analysis is available but slow, and fast models are not reliable at high local stress.

## Where to start

Start with a beam or shell model of the coil pack, and calibrate its stiffness against a finite-element run on simple shapes. Add a local correction near bends and supports, trained on finite-element results. Check the model on held-out coil packs and report where the correction is needed. Keep the full finite-element run for the final design check.

## What counts

A model that meets the accuracy target on held-out packs, runs in under a minute on one 8-core node, and reads the shared format meets the goal. Partial credit goes to a model that matches the force targets but not the local stress, if the local limits are clearly flagged.
