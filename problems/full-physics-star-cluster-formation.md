---
id: full-physics-star-cluster-formation
title: Full-physics simulation of a star cluster forming in one cloud
short: A simulation that follows a whole cloud, from turbulent gas to the stars it forms, including radiation and magnetic fields, in one run.
field: astrophysics
tags:
- star cluster
- star formation
- radiation
- magnetic fields
- simulation
difficulty: 88
benchmark: needed
status: open
reviewed: false
unlocks: Cluster formation could be predicted from the cloud it forms in, including the stars' masses, binaries and the gas they leave behind, instead of being put in by hand.
target:
- metric: Total stellar mass formed and its distribution in a held-out cloud model, versus a reference run with the same physics, relative error
  goal: ≤ 20 %
- metric: Conservation of mass, momentum and energy over a full run, relative drift
  goal: ≤ 1 %
- metric: Wall time for a cloud of 10⁴ solar masses from formation to 1 Myr after the first star, one 8-GPU node
  goal: ≤ 14 days
compute: A single cluster-forming run needs a GPU node for two weeks. A study of several clouds needs a small cluster for months.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Most stars form in clusters, inside clouds that are turbulent, magnetised and lit by the radiation of their young stars. Each of these pieces shapes the stars that come out. Simulations that include all of them at once are the only way to see how they interact, but each piece is hard to model on its own.

Full simulations must follow gas over many orders of magnitude in density, track radiation from the first stars, and form sink particles that stand for stars. Current runs make strong simplifications, and their results are sensitive to those choices, including how feedback is treated.

The problem asks for a simulation that forms a cluster from a turbulent cloud with radiation and magnetic fields, and whose stellar outcome is checked against a reference run with the same physics. It must conserve the basic quantities and must finish in a practical time on a small GPU node.

## Why it matters

Cluster theorists use these simulations to predict the stars, binaries and gas that a cloud leaves behind. Galaxy modellers need the outcome to set the star formation rate and the feedback in larger models.

## The benchmark

Status: **needed**.

Reference results come from runs with the same physics by established public codes on cloud models that the benchmark keepers hold back, chosen after the code is frozen. The harness reports the stellar mass error on that set, the conservation drift on a standard run, and the wall time on the stated GPU node.

## What exists today

Several research codes have simulated cluster formation with some of these physics, and a few runs have included radiation or magnetic fields. Full combinations are rare, and the cost of a single run is large. Results depend on the sink particle prescription and on feedback choices, which are not yet tested across codes.

## Where to start

Begin with an existing cluster-forming code that includes one of the missing physics pieces, and add the rest one at a time, checking each against a reference. Set up a standard cloud, and test the sink particle rule on a held-back case. Profile the code on the stated node and reduce the cost of the radiation step. Publish the code, the test suite and the run.

## What counts

A solution meets the target if it passes all three lines. Partial credit goes to a code that meets the conservation line on a standard cloud, and to a documented comparison of stellar mass on a shorter run.
