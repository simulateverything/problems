---
id: fast-thermal-history-planetary-cores
title: Fast thermal-history model for planetary cores
short: A quick model of how a planet's core cools over billions of years, tracking the growth of its solid inner core.
field: earth
tags:
- thermal-evolution
- parameterised-model
- core-cooling
- planetary-interiors
- ode
difficulty: 18
benchmark: needed
status: open
reviewed: false
unlocks: Teams could check, for every set of assumptions, whether a core could still drive a magnetic field today, in an afternoon.
target:
- metric: Core heat flow and inner-core radius at 4.5 billion years vs. a full one-dimensional thermal-evolution calculation, relative error
  goal: ≤ 5 %
- metric: Agreement with the closed-form cooling limit for constant conductivity, relative error
  goal: ≤ 0.5 %
- metric: Wall time for a 4.5 billion year history, one laptop CPU core
  goal: ≤ 1 s
compute: A parameterised model is a small set of ordinary differential equations. It runs in well under a second on a laptop, so the effort goes into writing and checking it.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A planet's core loses heat to the mantle above it, and as it cools, the solid inner core grows. Those changes set how long a dynamo can run. Full models of this history solve the heat flow in the core and mantle, and the growth of the inner core, over billions of years, with many uncertain inputs. Each run can take a long time.

A parameterised model replaces the full detail with a few equations for mean temperatures and the inner-core radius. It is much faster, which lets researchers test many assumptions in one sweep. The risk is that the simplifications hide effects a full model would show, such as the effect of light elements released at the inner-core boundary.

The ask is an open, documented thermal-history code that reproduces a full model within stated tolerances for a range of core sizes and heat-flow assumptions, and that runs in a fraction of a second.

## Why it matters

Planetary scientists use the model to test whether a core can still be convecting today, which matters for whether a planet has a present-day magnetic field. Mission teams use it to set prior ranges for core size and temperature before fitting gravity or magnetic data.

## The benchmark

Status: **needed**.

Reference answers come from a full one-dimensional thermal-evolution calculation for an Earth-like core, run with the same physical inputs. The harness runs the candidate over a grid of core sizes and heat-flow assumptions, in a hidden grid kept by the benchmark keepers, fixed before the code is frozen. It compares heat flow and inner-core radius at 4.5 billion years, and checks the closed-form cooling limit. Speed is measured on one laptop CPU core.

## What exists today

Parameterised thermal-history models for Earth's core have been used in many papers. They are simple enough that most groups write their own. Their results agree broadly with full models for Earth-sized cores, but agreement is weaker for other sizes and for models with light elements. Few open packages are checked against a shared benchmark, so the groups' versions are hard to compare.

## Where to start

Write the energy balance for the core and mantle as a pair of ODEs, with an inner-core growth law. Check the closed-form limit first. Then calibrate the heat-flow scaling against one full model and test it on other core sizes. Publish the code with its inputs, so others can reproduce the same numbers.

## What counts

The target is met when the model passes the accuracy lines and the runtime line on the held-back grid. Partial credit goes to a correct closed-form check, and to agreement with a full model at one core size.
