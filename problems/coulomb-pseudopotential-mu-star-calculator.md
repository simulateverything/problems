---
id: coulomb-pseudopotential-mu-star-calculator
title: A first-principles calculator for the Coulomb pseudopotential
short: A tool that computes the Coulomb repulsion term in Eliashberg theory from first principles, instead of setting it by hand.
field: quantum-matter
tags:
- coulomb-pseudopotential
- mu-star
- eliashberg
- superconductivity
- first-principles
difficulty: 25
benchmark: needed
status: open
reviewed: false
unlocks: Tc predictions would no longer depend on a hand-picked repulsion value, so the results of different groups can be compared more directly.
target:
- metric: Coulomb pseudopotential for 12 held-out conventional superconductors, against the values fitted to measured transition temperatures, mean absolute difference
  goal: ≤ 0.03
- metric: Wall time for one calculation per compound, one 16-core CPU node
  goal: ≤ 1 h
- metric: Licence
  goal: OSI-approved, builds from source
compute: Under an hour per compound on one CPU node, using density functional output.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: The open density functional code that gives the electronic states the repulsion is computed from.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Eliashberg theory includes a repulsive term between electrons, called the Coulomb pseudopotential, which reduces the pairing. Its value is often set to a standard number, and that choice has a large effect on the predicted transition temperature. Different groups use different values, which makes comparisons hard.

The term depends on the electronic states at the Fermi level and on the energy range over which the repulsion acts. Getting it from first principles is possible, but the cutoff for the energy range must be chosen with care.

The task is to build a calculator that takes density functional output for a conventional superconductor and returns the Coulomb pseudopotential, with a cutoff rule that is fixed in advance. It must agree with the values implied by measured transition temperatures on held-out compounds.

## Why it matters

Anyone predicting a transition temperature with Eliashberg theory would use it on day one to replace a guessed repulsion value with one that comes from the same calculation.

## The benchmark

Status: **needed**.

The reference values are the pseudopotentials implied by measured transition temperatures for held-out conventional superconductors, computed from the same Eliashberg equations. The benchmark keepers choose 12 held-out compounds after the calculator is frozen. Reference hardware is one 16-core CPU node. The harness reports the mean difference and the run time per compound.

## What exists today

The Coulomb pseudopotential is usually set to a standard value or fitted per compound. First-principles estimates exist in the literature and are used in some codes. A calculator with a fixed cutoff rule and a held-out check is not standard.

## Where to start

Compute the pseudopotential for one simple superconductor from its electronic structure, and compare with the standard value. Fix the energy cutoff rule on a training set of compounds. Then run the held-out set with the same rule, and report the spread of the differences.

## What counts

Meets the target if the difference and time lines hold on the held-out compounds. Partial credit goes to a value for one simple superconductor within 0.05 of the fitted value and to a fixed cutoff rule that is applied without per-compound changes.
