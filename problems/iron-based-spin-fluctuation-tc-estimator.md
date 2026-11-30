---
id: iron-based-spin-fluctuation-tc-estimator
title: A spin-fluctuation pairing estimator for iron-based superconductors
short: A tool that estimates the pairing strength of iron-based superconductors from their electronic structure and magnetic fluctuations, for comparison with measured transition temperatures.
field: quantum-matter
tags:
- iron-based-superconductors
- spin-fluctuations
- pairing
- critical-temperature
- electronic-structure
difficulty: 75
benchmark: needed
status: open
reviewed: false
unlocks: Materials groups could screen iron-based compounds and doping levels for higher transition temperatures, guided by a pairing estimate rather than trial synthesis alone.
target:
- metric: Ranking of 15 held-out iron-based compounds by estimated pairing strength, against their measured transition temperatures, Spearman correlation
  goal: ≥ 0.7
- metric: Estimated transition temperature for 8 held-out compounds, against measured values, mean absolute error
  goal: ≤ 5 K
- metric: Wall time per compound on top of a density functional calculation, one 64-core CPU node
  goal: ≤ 24 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: A day per compound on one CPU node, after the density functional step.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: The open density functional code that gives the electronic structure the estimate is built on.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Iron-based superconductors pair electrons through fluctuations of magnetic order, not only through lattice vibrations. Their transition temperatures depend on the detailed shape of several Fermi surfaces, and on how the electrons in different orbitals interact. Simple rules based on one band do not capture this.

The pairing strength can be estimated from the electronic structure and the spin fluctuations, but the result depends on the choice of model and on the approximations. Small changes to the orbital mixing can change the ranking of compounds.

The task is to build an estimator that takes the electronic structure of an iron-based compound and returns a pairing strength, with a stated approximation for the spin fluctuations. It must rank held-out compounds in agreement with their measured transition temperatures.

## Why it matters

Groups trying to raise the transition temperature of iron-based superconductors would use it on day one to choose which compounds or doping levels to synthesise first.

## The benchmark

Status: **needed**.

The reference is the measured transition temperature for held-out iron-based compounds, with the held-out set of 15 chosen by the benchmark keepers after the estimator is frozen. Eight of them are used for the temperature test. Reference hardware is one 64-core CPU node. The harness reports the rank correlation, the temperature error and the run time.

## What exists today

Spin-fluctuation pairing calculations for iron-based superconductors are published, and they reproduce the qualitative trends across families. Quantitative predictions for individual compounds are less reliable, and approximations vary between groups. A tool that is validated on held-out compounds is not standard.

## Where to start

Compute the electronic structure of one well-studied iron-based compound, and build the orbital model. Add the spin-fluctuation approximation and compute the pairing strength. Check that it reproduces the known trend across two families. Fix the settings on a training set, then run the held-out compounds and compare the ranking.

## What counts

Meets the target if the rank correlation, temperature error and time lines hold on the held-out compounds. Partial credit goes to a correct ranking of one family and to a pairing estimate that reproduces the trend across two families.
