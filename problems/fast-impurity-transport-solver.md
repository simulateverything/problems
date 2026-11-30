---
id: fast-impurity-transport-solver
title: Fast open solver for impurity transport in the core
short: A fast open code that tracks how heavy impurities spread through a hot tokamak plasma, so their effect on fusion power can be predicted during a run.
field: plasma
tags:
- impurity transport
- tokamak
- radiation
- transport code
- plasma
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Scenario planners could check impurity build-up in every planned discharge, and adjust the plan before it runs.
target:
- metric: Impurity density profiles for each charge state vs a reference transport code, held-out discharge profiles
  goal: Within 5%
- metric: Wall time for a 10-second discharge simulation, one 8-core CPU node
  goal: ≤ 1 min
- metric: Reads the shared discharge input format and runs all benchmark cases, pass/fail
  goal: All cases run
compute: A discharge simulation with a few impurity species is light. The cost is mostly in the number of radial points and time steps, and a laptop runs a case in minutes.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Tokamak plasmas pick up impurities from the walls, such as iron, nickel or tungsten. Heavy impurities radiate away energy even at small concentrations. Too many of them can cool the core and stop the fusion burn. Where they go, and how fast, depends on transport across the plasma.

Transport codes that follow each charge state of each impurity are the standard tool, and they are accurate. They are also slow when run inside scenario studies that need many discharges and many settings.

This problem asks for a fast, open impurity transport code. It must follow each charge state, match a reference transport code on held-out discharges, and run a discharge in about a minute on one small node.

## Why it matters

Scenario planners at tokamak facilities need to know whether impurities will build up in a planned discharge. On day one, a team would run the solver across a set of planned discharges and flag those where the radiated power crosses its limit.

## The benchmark

Status: **needed**.

Reference data are impurity profiles from a reference transport code on a public set of discharge profiles and transport coefficients. A held-out set of discharges is generated with a fixed seed after the solver is frozen, and each is checked against the reference code on the same inputs. The suite includes steady and transient cases.

The harness reports profile error and wall time on one 8-core CPU node.

## What exists today

Several impurity transport codes are in use at tokamak facilities. They are accurate, and most are run on CPUs in a few minutes per case. Some are not open, and fast reduced models are used for scans but can be wrong for strongly peaked profiles. Honest status: the physics is well established, but a fast, open code that follows all charge states is not standard.

## Where to start

Write the transport equation for each charge state with a fixed radial grid, using the coronal or collisional-radiative rates from public atomic data. Check against analytic steady-state profiles, then against a reference code on simple discharges. Speed it up with an implicit time step and a sparse solver. Test on held-out profiles and report where the error grows.

## What counts

A solver that meets the profile target on held-out discharges, runs a discharge in under a minute on one 8-core node, and runs the shared input set meets the goal. Partial credit goes to a solver that matches the reference for steady discharges only.
