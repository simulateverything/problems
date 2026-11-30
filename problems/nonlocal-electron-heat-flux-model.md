---
id: nonlocal-electron-heat-flux-model
title: Nonlocal electron heat-flux model for fusion capsules
short: A fast model of how heat moves through the hot electrons in a laser-driven capsule, when the usual simple formulas fail.
field: plasma
tags:
- electron transport
- heat flux
- inertial fusion
- nonlocal transport
- reduced model
difficulty: 68
benchmark: needed
status: open
reviewed: false
unlocks: Hydrodynamic codes could carry the correct heat flow for hot-spot and corona physics, without a full kinetic solve for every shot.
target:
- metric: Heat flux in steep-gradient test problems vs a kinetic Fokker-Planck reference, held-out profiles
  goal: Within 15%
- metric: Drive and burn-region temperature history in a 1D implosion vs kinetic reference, benchmark capsules
  goal: Within 5%
- metric: Overhead added to a 1D hydrodynamics step, one 16-core CPU node
  goal: ≤ 20%
compute: A kinetic reference for one steep-gradient profile takes hours on a CPU node. The reduced model adds a small cost to each hydrodynamic step.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In a laser-driven capsule, heat is carried by electrons. Where the temperature changes sharply, the electrons do not behave like a simple fluid. They carry heat from hotter regions into cooler ones, and the usual formula for that flow can be off by a large factor.

Full kinetic solves capture this, but they are too costly inside a hydrodynamic code that runs many steps. The fluid models used in practice are fast and calibrated to limits that do not always hold.

This problem asks for a model of nonlocal electron heat flux that can be added to a hydrodynamic code. It must match kinetic results in steep-gradient problems, and it must change the implosion history in the right way, all while adding only a small cost to each step.

## Why it matters

Capsule and corona physics teams use hydrodynamic codes to plan shots. On day one, a team would switch the heat-flux model in its code and check whether the predicted drive and burn history move in the direction the experiments show.

## The benchmark

Status: **needed**.

Reference data are kinetic Fokker-Planck solutions for steep-gradient test problems and one-dimensional implosions in public papers and public codes. A held-out set of profiles is generated with a fixed seed after the model is frozen, and each one is checked against a kinetic solve. Experimental data are used only as a final check.

The harness reports heat-flux error, implosion history error and the step overhead on one 16-core CPU node.

## What exists today

Nonlocal heat-flux models exist, such as flux-limited and kinetic-fit formulas, and some are in use in hydrodynamic codes. Each has a known regime where it works, and none is trusted across the full range of capsule conditions. Honest status: the physics is well studied, but a model that is both accurate across regimes and cheap enough to use every step is not yet standard.

## Where to start

Begin with a flux-limited formula and the known kinetic results for steep gradients. Replace the local formula with a nonlocal kernel whose width depends on the local mean free path, and fit its parameters to the kinetic reference. Test in a one-dimensional implosion and compare the history with the kinetic run. Measure the cost per step, since the model must stay cheap.

## What counts

A model that meets the heat-flux and history targets on held-out profiles and adds at most twenty percent to each step meets the goal. Partial credit goes to a model that matches the steep-gradient results but not the implosion history.
