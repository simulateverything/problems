---
id: pedestal-structure-reduced-model
title: Fast predictor of the pedestal height and width
short: A quick model of the steep edge step in a fusion plasma's pressure, which sets how much the core can hold.
field: plasma
tags:
- pedestal
- edge plasma
- confinement
- reduced model
- tokamak
difficulty: 52
benchmark: needed
status: open
reviewed: false
unlocks: Confinement predictions for a new machine could use a pedestal that follows from its shape and power, not a fixed guess.
target:
- metric: Pedestal top pressure vs the reference pedestal code or measured profiles, held-out discharges, relative error
  goal: ≤ 15 %
- metric: Pedestal width vs reference, held-out discharges, relative error
  goal: ≤ 25 %
- metric: Time per equilibrium and power point, one 64-core CPU node
  goal: ≤ 10 s
compute: CPU time for the model. Reference data comes from pedestal stability calculations and from public measured profiles.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The pedestal is a narrow region at the plasma edge where the pressure rises steeply. A higher pedestal means more energy in the core and better confinement, so the pedestal height is a main target in reactor design. It is set by a balance between the drive from the pressure gradient and the instabilities that the gradient triggers.

Simple models give the height and width in terms of the plasma shape and heating power. They are useful, but their accuracy depends on how the edge is modeled. More detailed calculations combine stability codes with transport models, and they are costly to run for every design point.

The problem asks for a reduced pedestal model that is fast, and that predicts the pedestal height and width on discharges it was not built from.

## Why it matters

Reactor and tokamak design teams need the pedestal to estimate fusion output. On day one, a team could estimate the core performance of a candidate design, with an edge that follows from its shape and heating power.

## The benchmark

Status: **needed**.

The reference is a set of pedestal values from a published pedestal stability and transport calculation, plus measured profiles from public discharges. The held-out discharges are chosen and frozen before the model is built, and a further set is generated after the model is frozen. The harness reports the pressure and width errors and times one equilibrium and power point on one 64-core CPU node.

## What exists today

Reduced pedestal models that combine stability limits with a width scaling are in use in design studies and transport codes. They match many measured discharges well. They are less certain for new shapes and for high-density or impurity-seeded regimes, and their error bars are not always stated. Full calculations give better detail but cost far more.

## Where to start

Start by collecting the public discharges and the reference calculations, and freeze a held-out set early. Build the simplest model that uses the known stability limit, then add the width scaling. Test each term on held-out discharges. Keep a record of the regimes where the model is least accurate, such as high density, and report them. Avoid fitting the whole dataset at once.

## What counts

A model that meets the pressure, width and timing targets on the held-out discharges meets the problem. Partial credit goes to a model that predicts the pedestal height on the reference set but not the width, or one that matches measured discharges in a single regime only.
