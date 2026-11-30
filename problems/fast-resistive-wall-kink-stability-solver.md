---
id: fast-resistive-wall-kink-stability-solver
title: Fast resistive-wall kink stability solver for tokamak shapes
short: A quick tool that checks whether a tokamak plasma stays stable against large-scale kinks, when the nearby metal wall slows the instability.
field: plasma
tags:
- mhd
- kink
- resistive wall
- stability
- tokamak
difficulty: 45
benchmark: needed
status: open
reviewed: false
unlocks: Pulse designs could check the wall-limited beta for a new shape in minutes, instead of waiting for a full stability study.
target:
- metric: Beta limit (highest stable pressure) vs a full resistive-wall stability code, benchmark shapes, relative error
  goal: ≤ 5 %
- metric: Growth rate of the resistive wall mode vs the reference code, benchmark cases, relative error
  goal: ≤ 15 %
- metric: Time per beta scan of one shape, one 64-core CPU node
  goal: ≤ 10 min
compute: A CPU node for the solver. Reference calculations from a full stability code run on a cluster.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A tokamak plasma with a high pressure is prone to large-scale kinks, which bend the whole plasma column. A metal wall close to the plasma can slow this growth, but only if the plasma rotates and the wall is placed well. The highest pressure that stays stable, the beta limit, sets how much fusion power a design can reach.

The calculation couples the plasma's kink mode to the currents induced in the wall, and the wall's slow decay is part of the answer. Full stability codes can do this, but each shape takes a long time, so designers rarely scan the whole range.

The problem asks for a fast solver that gives the beta limit and the wall mode growth rate for a given shape, and that matches a full stability code on held-out shapes.

## Why it matters

Tokamak designers need the beta limit to set the power target and the wall design. On day one, a team could scan candidate shapes and see which ones reach the target pressure with the wall as designed.

## The benchmark

Status: **needed**.

The reference is the beta limit and the wall mode growth rate from a full resistive-wall stability code on a set of benchmark shapes. The held-out shapes are generated after the solver is frozen. The harness compares the beta limits and growth rates on the held-out set, and times one beta scan on one 64-core node.

## What exists today

Full resistive-wall stability codes are established and widely used, and they capture the physics well. They are slow per shape. Fast reduced models for the beta limit exist, and they work well for shapes near the fitted set. The accuracy of the growth rate for strongly shaped or rotating plasmas is less well mapped.

## Where to start

Start with a circular benchmark shape and reproduce the ideal wall limit first, then the resistive wall limit. Add the wall current model and check the growth rate against the reference. Test rotation as a second step, since it changes the result. Report the shapes where the reduced solver departs from the full code, and the size of the departure.

## What counts

A solver that meets the beta limit, growth rate and timing targets on the held-out shapes meets the problem. Partial credit goes to a correct ideal-wall limit without the wall physics, or to a solver that matches the beta limit on circular shapes only.
