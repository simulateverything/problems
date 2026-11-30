---
id: radiative-collapse-impurity-disruption-model
title: Model of radiative collapse of the plasma during a disruption
short: A model of the stage of a fusion disruption in which impurities radiate away the plasma's heat, which sets how fast the plasma cools.
field: plasma
tags:
- disruption
- impurities
- radiation
- radiative collapse
- tokamak
difficulty: 52
benchmark: needed
status: open
reviewed: false
unlocks: Impurity mitigation plans could be designed against the cooling time they actually produce, not a generic rule.
target:
- metric: Cooling time (time for electron temperature to drop by a factor of e) vs measured values on held-out public discharges, relative error
  goal: ≤ 30 %
- metric: Radiated power fraction vs the reference impurity transport and radiation code on a held-out case, absolute error
  goal: ≤ 0.1
- metric: Time per scenario, one 64-core CPU node
  goal: ≤ 1 min
compute: A CPU node for the model. Reference data comes from public measured discharges and from a radiation code run on a cluster.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Once a disruption has started, impurities in the plasma can radiate away its heat very quickly. The radiation depends on how many impurities are present, on their charge states, and on the electron temperature. As the plasma cools, the radiation rises, which can drive a sudden collapse of the temperature.

The radiation rate is set by atomic data for each impurity, and the impurity charge states depend on the plasma temperature and on how fast the plasma cools. Detailed codes handle this, but the time they need to follow the coupled cooling is significant, and the results depend strongly on the impurity inventory.

The problem asks for a model of the radiative collapse that predicts the cooling time and radiated fraction, and matches a reference code and measured discharges on held-out cases.

## Why it matters

Disruption mitigation planners use impurity injection to control the cooling and the wall load. On day one, a team could compare impurity choices and amounts, and see which one cools the plasma in time.

## The benchmark

Status: **needed**.

The reference is measured cooling times from public discharges, and radiated fractions from a detailed radiation and impurity transport code for a set of impurity amounts and temperatures. Held-out cases are chosen before the model is built, and a further set is generated after the model is frozen. The harness compares cooling times and radiated fractions on the held-out cases, and times one scenario on one 64-core node.

## What exists today

Coronal equilibrium radiation tables and simple cooling models are used in disruption studies and match many discharges. The charge state balance is not in equilibrium during fast cooling, so simple models can be off. Detailed codes capture it but are slow. A reduced model checked against measured cooling times across devices is not standard.

## Where to start

Start with the coronal equilibrium radiation rate and check the cooling time against the measured values. Add the non-equilibrium charge state correction for the fast cooling cases, and test it on held-out cases. Keep track of which impurities the model is built for. Report the impurity amounts and temperatures where the model is least accurate.

## What counts

A model that meets the cooling time, radiated fraction and timing targets on the held-out cases meets the problem. Partial credit goes to a model that matches the cooling time in equilibrium cooling only, or one that matches the radiated fraction on one impurity species.
