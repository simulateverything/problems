---
id: topology-unfreezing-fine-lattices
title: Topological sector unfreezing for continuum-limit ensembles
short: A method that lets lattice gauge ensembles move between topological sectors at fine lattice spacing, where standard simulations get stuck.
field: particle
tags:
- lattice-qcd
- topology
- open-boundary-conditions
- continuum-limit
- monte-carlo
difficulty: 80
benchmark: needed
status: open
reviewed: false
unlocks: Results at the finest lattice spacings would no longer be biased by a frozen topological charge, which is a known problem for some quantities near the continuum limit.
target:
- metric: Autocorrelation time of the topological charge at the finest stated lattice spacing, relative to standard HMC on the same ensemble, one 8-GPU node
  goal: ≥ 5× shorter
- metric: Topological susceptibility against a reference run with open boundary conditions, relative error
  goal: ≤ 2%
- metric: Sampling of all topological sectors up to charge ±3 in a held-out run
  goal: 'Pass / fail: all sectors sampled'
compute: Simulations at the finest spacing dominate. Each run needs many long trajectories on a large lattice.
starting_points:
- name: Grid
  url: https://github.com/paboyle/Grid
  note: Lattice framework that supports open boundary HMC and standard ensembles.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

In lattice simulations with periodic boundaries, the topological charge of the gauge field tends to freeze as the lattice spacing shrinks. The simulation then stays in one sector for a very long time, and observables that depend on the charge are biased. This is a known problem for the continuum limit, and it becomes worse as the spacing decreases, since the cost of tunnelling between sectors grows.

One remedy uses open boundary conditions, which allow the charge to fluctuate, but it introduces boundary effects that have to be removed. Other remedies use metadynamics or multi-scale updates, each with its own bias that must be corrected.

The ask is a method that gives fast sector mixing at the finest spacing, with boundary or other biases removed by a tested procedure, and with a topological susceptibility that agrees with a reference run.

## Why it matters

The topological susceptibility sets the size of the eta-prime mass and of some axion-related inputs. Groups that need precise values at fine spacings rely on these simulations, and frozen topology adds an uncontrolled error.

## The benchmark

Status: **needed**.

The reference is a set of long open-boundary runs at a stated fine spacing, with the boundary corrections published with the ensemble. The held-out part is a fresh set of simulations at a spacing chosen after the method is frozen. The harness measures autocorrelation times, the topological susceptibility against the reference, and whether all sectors up to ±3 are sampled. Reference hardware is one 8-GPU node.

## What exists today

Open boundary conditions are used in several large ensembles, and they reduce freezing at the cost of boundary artefacts. Metadynamics and related methods have been tested in small studies. Combined approaches are an active area, and no one method is accepted as the standard for all actions and spacings. Standard HMC remains the production default.

## Where to start

Reproduce the topological freezing on a coarse periodic ensemble, and measure the autocorrelation time of the charge. Add open boundary conditions and check the boundary correction on a test observable. Test a second method, such as a small metadynamics bias with reweighting, at the same spacing. Compare the two, and fix the choice rule before running at the finest spacing.

## What counts

The method meets the target if it mixes sectors at the stated spacing, and its topological susceptibility agrees with the held-out reference within the stated error. Partial credit goes to correct sector mixing on a coarse ensemble, and to a documented bias correction that is checked against a reference run.
