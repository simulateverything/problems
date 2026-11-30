---
id: light-element-core-convection-model
title: Core convection driven by light elements in iron cores
short: A model of how lighter elements released as a planet's core solidifies stir the liquid iron above.
field: earth
tags:
- planetary-core
- compositional-convection
- inner-core
- double-diffusion
- fluid-dynamics
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Dynamo modellers could tell how much of a planet's magnetic field comes from light-element buoyancy rather than heat, and test that against measured fields.
target:
- metric: Compositional buoyancy flux vs. a reference direct simulation in a 3D spherical shell, relative error
  goal: ≤ 5 %
- metric: Inner-core growth over 1 billion years for a reduced model vs. a full 3D reference run, relative error
  goal: ≤ 10 %
- metric: Wall time for a 1 billion year thermal-compositional run, one 64-core CPU node
  goal: ≤ 1 day
compute: Full 3D reference runs are very costly. The target needs a reduced model fitted to a few such runs, and then used across a parameter sweep.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

As a planet's iron core cools, its inner part can freeze out. The freezing pushes lighter elements, such as sulfur or oxygen, into the liquid above. These elements are buoyant, so they rise and stir the core. For some planets, this stirring may matter as much as the heat flow in driving the magnetic field.

The problem is that the buoyancy depends on how the light elements split between solid and liquid, on how fast the inner core grows, and on flow at scales far below the core size. Full three-dimensional runs can resolve this only for limited spans of time. Simple models often count only the heat, and that can misstate the field's strength and timing.

The ask is a reduced model of core convection that includes compositional buoyancy, calibrated against a small set of full three-dimensional runs, and that predicts inner-core growth and buoyancy flux across a parameter sweep.

## Why it matters

Geophysicists who model planetary dynamos use the reduced model to ask whether a given core can power a field over billions of years. On day one they would sweep the light-element content and see which settings change the predicted field.

## The benchmark

Status: **needed**.

The reference is a set of full three-dimensional spherical-shell runs with compositional buoyancy, computed with an open spectral code, at parameters chosen before the reduced model is frozen. The harness compares buoyancy flux and inner-core growth against these runs, and checks predictions at a fresh set of parameter values held back from the developer. Speed is measured on one 64-core CPU node.

## What exists today

Thermal-only parameterised models are the most used tools for core evolution, and some add a simple compositional term. Three-dimensional dynamo simulations with compositional buoyancy exist, but mostly at parameters far from the real core. The link between the two is handled largely by judgement, and reduced models that include light elements have not yet been checked widely.

## Where to start

Build the one-dimensional energy and composition balance first, with a simple inner-core growth law. Then fit the buoyancy-flux scaling to a few short 3D runs at moderate parameters. Check the scaling on held-out 3D parameters before using it for long runs. Record the uncertainty in the fitted scaling and carry it through to the output.

## What counts

The target is met when the reduced model passes the accuracy lines and the runtime line on the withheld parameter set. Partial credit goes to a fitted buoyancy scaling that passes the 3D check at one parameter set, and to a one-dimensional model that reproduces the thermal-only limit.
