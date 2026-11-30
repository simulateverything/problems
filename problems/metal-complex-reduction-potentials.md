---
id: metal-complex-reduction-potentials
title: Reduction potentials of metal complexes in solution
short: Predicts the voltage at which a metal complex gains or loses an electron in solution, a value that matters for catalysts, dyes and batteries.
field: chemistry
tags:
- redox-potential
- metal-complexes
- electrochemistry
- solvation
- catalysts
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Catalyst and battery researchers could compare candidate metal complexes by their voltage before making them, and narrow the search to a few that have the right potential.
target:
- metric: Mean absolute error of reduction potentials vs measured values in the same solvent, held-out transition-metal complexes
  goal: ≤ 0.15 V
- metric: Wall time for one potential prediction for a 60-atom complex, one 32-core CPU node
  goal: ≤ 2 days
- metric: 'Pass/fail: method handles complexes with at least two common oxidation states without manual choice of spin state'
  goal: 'Yes'
compute: Needs quantum calculations of several charge and spin states of each complex, with solvation. The number of states and the solvent model set the cost.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Metal complexes drive a wide range of chemistry. Their voltage tells whether they can accept or give electrons, and so whether they can catalyse a reaction or work as a redox dye. The voltage depends on the metal, its ligands and the solvent.

Predictions are harder for metal complexes than for organic molecules. Several spin states and oxidation states can be close in energy, and the answer depends on which one is chosen. Solvation of a charged metal centre is also hard to describe with simple models.

The task is to build a method that predicts reduction potentials for transition-metal complexes in a stated solvent, handling spin and oxidation-state choices in an automated way, and tested on held-out complexes.

## Why it matters

Catalysis groups and battery developers would use it on day one to compare complexes and pick candidates with suitable potentials. It shortens the list of complexes that need synthesis and electrochemical testing.

## The benchmark

Status: **needed**.

Reference data are measured reduction potentials of metal complexes in the same solvent, from published electrochemistry studies. The benchmark keepers hold out complexes with metals and ligands not used in tuning. The harness reports potential errors and checks that spin choices are made automatically, on the stated CPU node.

## What exists today

Quantum methods for metal-complex potentials are used in research, with continuum solvent models. Errors of a few tenths of a volt are common, and spin-state choice often needs an expert. Few open tools automate these choices, and there are few held-out benchmark sets for metal complexes.

## Where to start

Start with a family of first-row metal complexes with a well-measured redox couple in one solvent. Compute the potential for each spin and oxidation state, and check which choice matches experiment. Automate that choice with a rule, then test on complexes held out from the family. Keep the solvent model fixed, and record each spin choice so that a reader can check it.

## What counts

Meets the target if the error, timing and automated-spin lines all hold on held-out complexes. Partial credit goes to a method that meets the error line for one metal family, with the family named.
