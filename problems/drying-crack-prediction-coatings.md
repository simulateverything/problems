---
id: drying-crack-prediction-coatings
title: Crack onset in drying battery coatings
short: A model that predicts the coating thickness at which a drying battery electrode starts to crack or peel off its metal foil.
field: energy
tags:
- drying cracks
- coating mechanics
- battery electrodes
- fracture
- finite elements
difficulty: 72
benchmark: needed
status: open
reviewed: false
unlocks: Coating lines could be set up to avoid cracks and delamination the first time they run a new recipe, which cuts scrap and lost production time.
target:
- metric: Critical thickness for crack onset per drying condition, compared with a finite-element fracture reference on 40 held-out conditions; mean relative error
  goal: ≤ 10%
- metric: Crack or no-crack classification on held-out drying conditions; accuracy
  goal: ≥ 90%
- metric: Wall time for one 1 m coating drying simulation, one 32-core CPU node
  goal: ≤ 1 h
compute: A few CPU-months for model building and reference runs. Each reference fracture run needs a few hours on a 32-core node.
starting_points:
- name: FEniCS
  url: https://fenicsproject.org
  note: Open finite-element platform suitable for coupled drying and fracture problems.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

As a battery coating dries, the solvent leaves and the layer shrinks. The shrinking layer is held to the metal foil underneath, so it builds stress. If the stress gets too high, the coating cracks or lifts away from the foil. Cracks and delamination are a major cause of scrap, and they depend on the coating thickness, the drying rate, the binder and the foil. Their onset is hard to predict because it depends on how the drying front moves and on how the material fractures.

The problem is to write a model that couples drying, shrinkage and fracture in a coating on a foil, and predicts the thickness at which cracks start and whether they appear under a given drying profile. The model must respond correctly to changes in drying rate and binder content.

A working tool would let a coating line set its speed and drying zones to avoid cracks on the first run of a new recipe.

## Why it matters

Coating engineers set drying profiles and coating thickness for every new electrode recipe. On day one, an engineer would test a set of drying profiles in the model and keep the ones that stay below the crack threshold, which narrows the trial runs on the line.

## The benchmark

Status: **needed**.

Reference thresholds come from a finite-element fracture model with a fixed open implementation, run on 40 drying conditions chosen and kept by the benchmark keepers. The 40 conditions form a blind set, generated after the solver is frozen and not disclosed until then. The harness reports threshold error and classification accuracy on this set, and measures the run time for a 1 m coating on one 32-core CPU node.

## What exists today

Finite-element and phase-field models of drying cracks exist for ceramics and paints, and some have been adapted to battery coatings. Battery-specific fracture data are scarce and often come from a small number of recipes. Current models usually treat the binder with simple elastic laws, and the link between drying rate and crack onset is not yet well tested across recipes.

## Where to start

Start with a one-dimensional drying and shrinkage model that gives the stress in the coating. Add a simple cohesive-zone fracture criterion at the coating-foil interface and at the surface. Calibrate the fracture energy on a few reference runs, then test on held-out conditions. Check each step with a stress balance. Keep the first version two-dimensional, and add the third dimension only if it changes the threshold.

## What counts

A submission meets the target if all three lines are met on the held-out conditions. Partial credit goes to a one-dimensional model that meets the classification line, and to a documented fracture model that others can rerun with new recipe parameters.
