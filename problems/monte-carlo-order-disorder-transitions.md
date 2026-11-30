---
id: monte-carlo-order-disorder-transitions
title: Monte Carlo prediction of order-disorder transition temperatures in alloys
short: A method that predicts the temperature at which an alloy's atoms stop ordering on a lattice and begin to mix, using large lattice simulations with a fitted energy model.
field: materials
tags:
- order-disorder
- monte-carlo
- alloys
- phase-transitions
- lattice-models
difficulty: 48
benchmark: needed
status: open
reviewed: false
unlocks: Transition temperatures for ordering in alloys could be estimated for many compositions in a day, instead of one slow expert study at a time.
target:
- metric: Order-disorder transition temperature for 10 binary alloys with measured values, mean absolute error
  goal: ≤ 50 K
- metric: 'Finite-size error: difference in predicted transition temperature between 10⁵-site and 10⁶-site lattices, for the same energy model'
  goal: ≤ 10 K
- metric: Wall time for a full transition scan over 20 compositions, one 64-core CPU node
  goal: ≤ 48 h
compute: Monte Carlo on large lattices needs a few thousand CPU-hours across a composition scan. The energy model comes from a fitted cluster expansion or a machine-learned model.
starting_points:
- name: Materials Project
  url: https://materialsproject.org
  note: Provides computed ordered structures that help test the energy model.
- name: ASE
  url: https://wiki.fysik.dtu.dk/ase/
  note: Helps set up lattices and sampling runs.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Many alloys order on their crystal lattice at low temperature, with atoms of each type settling into regular positions, and they become disordered above a transition temperature. The transition matters for strength, magnetism and electrical behaviour. Estimating it needs Monte Carlo sampling on large lattices, and the answer is sensitive to lattice size and to the accuracy of the energy model.

This problem asks for a method that takes a fitted energy model for a binary alloy and predicts the order-disorder transition temperature over a range of compositions. It should use lattice sizes large enough that finite-size effects are small, and it should be validated against measured transition temperatures for known alloys.

The difficulty is making the sampling converge near the transition, where the simulation slows down and the results can depend on the starting state.

## Why it matters

Metallurgists designing heat treatments need to know whether an alloy will order during cooling, because ordering changes its strength and ductility. On day one they would scan transition temperatures across a composition range for a candidate alloy and choose a cooling route.

## The benchmark

Status: **needed**.

Measured order-disorder transition temperatures for 10 binary alloys from the scientific literature are used as the reference, and the energy model is fixed in advance. Finite-size error is checked by comparing lattices of two sizes. A held-out set of 10 alloys is kept by the benchmark keepers, and the composition scan is revealed after the method is frozen. Reference hardware is one 64-core CPU node.

## What exists today

Monte Carlo sampling on cluster expansions is a standard way to estimate ordering transitions, and many published studies use it. Results are sensitive to lattice size, sampling length and the energy model, and these settings are often chosen by hand. A tool with a fixed protocol and a hidden benchmark is not yet common.

## Where to start

Pick one binary alloy with a well-measured ordering transition, and fit or use a simple energy model. Run Monte Carlo on a lattice of 10⁴ sites over a range of temperatures, and locate the transition from the heat capacity or the order parameter. Repeat for larger lattices to check finite-size effects. Then automate the protocol for other compositions, keeping all settings in one file.

## What counts

A solution meets the target if the held-out transition temperatures are within 50 K on average and the finite-size error is within 10 K, all within the time limit. Partial credit goes to a protocol that reproduces the transition for one alloy within 50 K and reports its finite-size error.
