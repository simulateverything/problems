---
id: fast-pka-thermodynamic-cycle-learned
title: Fast pKa predictions for drug-like molecules from a thermodynamic cycle
short: Predicts pKa values in seconds to minutes, using a quantum calculation of the free energy change plus a learned correction for water.
field: chemistry
tags:
- pka
- thermodynamic-cycle
- machine-learning
- drug-design
- acidity
difficulty: 28
benchmark: needed
status: open
reviewed: false
unlocks: Medicinal chemists could check the charge state of every candidate in a large library before ordering or testing any of them.
target:
- metric: Mean absolute error of pKa vs measured values, held-out drug-like molecules
  goal: ≤ 0.6 pKa units
- metric: Time to predict pKa for one 40-atom molecule, one 8-core CPU node
  goal: ≤ 2 minutes
- metric: 'Pass/fail: method returns a value for molecules with one or more titratable sites'
  goal: 'Yes'
compute: Each prediction needs a few quantum calculations in the gas phase and in a continuum solvent, plus a fast model. A CPU node handles a library in a day.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

pKa values decide how a drug molecule is charged at the pH of the body. Experiments measure them slowly, and each new molecule needs its own sample. Predictions are needed for whole libraries, not one molecule at a time.

A thermodynamic cycle splits the problem into a gas-phase part and a solvent part. The gas-phase part can be calculated with a quantum method. The solvent part is hard to get right with a simple continuum model, which can be off by a unit or more for some charged groups.

The task is to build a fast pKa method that uses a quantum cycle plus a learned correction, and to show that its errors on held-out drug-like molecules meet a stated target.

## Why it matters

Medicinal chemists use pKa to design molecules that stay in the right charge state. On day one they would run the method over a virtual library and drop candidates whose charge state is wrong for their target.

## The benchmark

Status: **needed**.

Reference data are measured pKa values for drug-like molecules from published compilations and public chemistry databases. The benchmark keepers hold out a set of molecules with functional groups not in training. The harness reports pKa error on held-out molecules and run time on the stated CPU node.

## What exists today

Quantum thermodynamic-cycle pKa methods exist in several research codes. They work well for simple groups, but their accuracy drops for charged or unusual groups. Empirical pKa predictors are fast and widely used. They are weaker for new chemical space, and few open tools combine quantum and learned parts with a held-out test.

## Where to start

Start with simple acids and bases, where measured pKa values are common. Compute gas-phase energies and continuum solvation for each, and build the cycle. Measure the raw error, then fit a correction for each functional group. Test on molecules that include groups not seen in training. Report the error for each group separately, so that the weak groups are visible.

## What counts

Meets the target if the error, timing and returns-a-value lines all hold on held-out molecules. Partial credit goes to a method that meets the error line for one set of functional groups, with the set named.
