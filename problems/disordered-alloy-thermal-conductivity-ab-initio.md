---
id: disordered-alloy-thermal-conductivity-ab-initio
title: Thermal conductivity of disordered alloys from first principles
short: A method to predict how well a mixed-composition crystal conducts heat, using quantum calculations and little guesswork.
field: electronics
tags:
- alloy
- thermal conductivity
- first principles
- disorder
- phonon
difficulty: 72
benchmark: needed
status: open
reviewed: false
unlocks: Materials teams could screen alloy compositions for heat-spreading layers before growing any samples.
target:
- metric: Thermal conductivity of three disordered alloys at 300 K, relative error vs measured values on held-out compositions
  goal: ≤ 15 %
- metric: Rank correlation over ten held-out compositions, predicted vs measured conductivity (Spearman)
  goal: ≥ 0.8
- metric: Calculation cost per composition, one 64-core CPU node
  goal: ≤ 1 day
compute: A few CPU nodes per composition, with density functional theory for the force constants on each random supercell.
starting_points:
- name: Quantum ESPRESSO
  url: https://www.quantum-espresso.org
  note: Provides the density functional theory inputs for the force constants.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Mixed-composition crystals, such as silicon-germanium, conduct heat less well than either pure end member. The atoms are arranged at random, which scatters phonons in ways a perfect crystal does not. Predicting the reduction needs both the atomic disorder and the lattice vibrations.

The standard approach uses supercells of random structures and a phonon calculation for each. Anharmonic effects and the disorder interact, and the cost of a full treatment grows fast. Coarse approximations are quick but can be off by large amounts.

The task is to build an open method that predicts alloy conductivity within a stated error. It is tested on compositions measured after the method is frozen.

## Why it matters

Thermoelectric and thermal-barrier researchers use these predictions to choose compositions before growing samples. On day one a team could shortlist the compositions worth growing from a list of hundreds.

## The benchmark

Status: **needed**.

Reference values are measured thermal conductivities of disordered alloys from the published literature, each source listed in the release. A held-out set of compositions, chosen after the method is frozen, tests generalisation. Ranking performance is measured with the rank correlation over ten compositions. Costs are timed on one 64-core CPU node. Report the supercell size and the anharmonic treatment.

## What exists today

Calculations of disorder effects on heat flow exist for several alloys, using supercell and perturbative methods, and open phonon codes handle the harmonic part. Predictions for new compositions are often rough, and few open workflows check them on held-out data. The physics is known and the best methods are expensive; an automated, checked workflow is missing.

## Where to start

Start with a pure crystal and reproduce its measured conductivity with a standard phonon workflow. Then add one known alloy with random substitution in a supercell, and compare the number to measurement before adding more compositions. Automate the supercell sampling and the convergence checks. Report the uncertainty from the supercell choice. Quantum ESPRESSO can supply the density functional theory inputs.

## What counts

A solution meets the target when the held-out errors and rank correlation are within limits and each composition fits the cost limit. Partial credit for a correct pure-crystal result and for a working single-alloy calculation.
