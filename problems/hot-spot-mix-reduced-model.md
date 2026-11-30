---
id: hot-spot-mix-reduced-model
title: Reduced model of hot-spot mix in fusion capsules
short: A fast model of how the cold shell material mixes into the hot core of an imploding fusion capsule, and how much that cools the fusion burn.
field: plasma
tags:
- hot spot mix
- inertial fusion
- rayleigh-taylor instability
- reduced model
- capsule
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Capsule designers could predict mix for each shell design in seconds, and drop designs whose fusion burn is quenched by mix.
target:
- metric: Mix mass fraction in the hot spot vs 3D multi-material hydrodynamics reference, held-out capsule designs
  goal: Within 20%
- metric: Predicted neutron yield reduction from mix vs 3D reference, held-out designs
  goal: Within 25%
- metric: Wall time per capsule design, one 16-core CPU node
  goal: ≤ 30 s
compute: A 3D reference simulation of one capsule takes days on a large machine. The reduced model should run in seconds, with the reference used to build the training set.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A fusion capsule works only if its hot centre stays hot while the cold shell is squeezed onto it. Instabilities at the interface between shell and core let shell material mix into the hot spot. Cold material in the hot spot cools it, and the fusion burn can stop early.

The mix depends on the detailed shape of the capsule, the roughness of the surfaces and the drive. Full three-dimensional simulations capture it, but a single run takes days, and designers need many shell designs. Simple mix models are fast but are calibrated to a few past shots.

This problem asks for a reduced model of hot-spot mix that predicts the mixed mass and the resulting drop in neutron yield for a capsule design. It must match a three-dimensional reference on held-out designs, and it must run in seconds per design.

## Why it matters

Capsule design teams use mix predictions to choose shell thickness and surface quality. On day one, a team would run the model on a list of shell designs and send only the ones with low predicted mix to the three-dimensional runs.

## The benchmark

Status: **needed**.

Reference data are three-dimensional multi-material hydrodynamics results on a public set of capsule designs with seeded surface perturbations. A held-out set of designs is generated with a fixed seed after the model is frozen, and each is checked against a full three-dimensional run. Published experimental yields are used only for a final sanity check.

The harness reports mix and yield error and wall time on one 16-core CPU node.

## What exists today

Three-dimensional simulations capture mix well, and some two-dimensional and analytic models are used for design. Analytic mix models are fast and calibrated to a few shots, and they can be wrong for new designs. Honest status: the physics is known, but a reduced model that predicts mix for a wide range of designs is not yet established.

## Where to start

Begin with a turbulent mixing model, such as a buoyancy-drag or mix-width formulation, and calibrate its constants on the three-dimensional reference. Add the effect of the perturbation spectrum and the drive, then test on held-out designs. Keep the three-dimensional runs for training and checking, and report where the model falls outside its calibrated range.

## What counts

A model that meets the mix and yield targets on held-out designs and runs in thirty seconds per design meets the goal. Partial credit goes to a model that matches the mix target but not the yield target, or that covers only the designs with a single perturbation spectrum.
