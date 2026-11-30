---
id: spin-dynamics-liquid-core-planets
title: Spin dynamics of planets with liquid cores
short: A model of how a planet's spin wobbles when its liquid core is not rigidly locked to the mantle.
field: earth
tags:
- rotation
- precession
- nutation
- liquid-core
- planetary-interiors
difficulty: 55
benchmark: needed
status: open
reviewed: false
unlocks: Mission teams could read a planet's core state from its tiny wobble, and predict how the wobble changes with each new measurement.
target:
- metric: Free core nutation period vs. analytic two-layer theory, relative error
  goal: ≤ 1 %
- metric: Predicted rotation-axis wobble amplitude for a three-layer planet vs. a reference numerical integration, relative error
  goal: ≤ 5 %
- metric: Wall time for a 10⁶-year integration, one laptop CPU core
  goal: ≤ 1 min
compute: The equations are ordinary differential equations for rotation in a few layers, cheap to integrate. The cost lies in adding viscous and electromagnetic coupling.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A planet spins like a top, and its axis wobbles slowly under the pull of other bodies. If its core is liquid and not rigidly locked to the mantle, the core can turn on its own schedule. This adds a small extra wobble, called free core nutation, whose period depends on the core's size and shape and on how strongly it is coupled to the mantle.

Measuring that wobble is one of the few ways to learn about a planet's core without landing on it. Current models often use a rigid or simple coupling law. Coupling from the magnetic field and from viscosity can change the period, and these effects are hard to include and usually added by hand.

The ask is a tool that integrates the rotation of a layered planet with a fluid core, including viscous and electromagnetic coupling. It must reproduce known analytic results and a reference integration for multi-layer cases, and be fast enough for long time spans.

## Why it matters

Planetary geodesists and mission teams use the model to turn measured spin and axis data into a core size and a coupling strength. On day one they would check whether a planned measurement can detect the core's wobble, and fit the model to the latest data.

## The benchmark

Status: **needed**.

Analytic two-layer results give exact periods to check the solver. For multi-layer planets, a reference numerical integration with fine time steps, using the same equations, gives the target wobble amplitudes. The harness runs planet models with core sizes and coupling laws in a hidden set kept by the benchmark keepers, and reports the nutation period and wobble amplitude. Speed is measured on one laptop CPU core.

## What exists today

Analytic and semi-analytic models of rotation with a liquid core are standard in geodesy and are fast. They handle rigid coupling and simple viscous coupling well. Electromagnetic coupling and multi-layer structures are usually added as extra terms that have not been checked against a common reference, so their effect on the wobble is uncertain.

## Where to start

Start from the two-layer analytic equations for free core nutation, and reproduce the known period. Then write the general multi-layer system as ODEs and check it against the two-layer case. Add viscous coupling, then electromagnetic coupling, one at a time. Use a long integration to confirm the amplitude stays stable.

## What counts

The target is met when the model passes the analytic check and the multi-layer comparison, and meets the runtime line on the withheld set. Partial credit goes to the analytic check, and to a three-layer model with rigid coupling.
