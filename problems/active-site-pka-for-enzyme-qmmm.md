---
id: active-site-pka-for-enzyme-qmmm
title: Protonation states of catalytic residues, predicted before a QM/MM run
short: A tool that predicts which catalytic residues in an enzyme are charged, so that the reaction model starts from the right state.
field: biology
tags:
- pka
- protonation
- enzymes
- active sites
difficulty: 30
benchmark: needed
status: open
reviewed: false
unlocks: Enzyme modellers would stop guessing protonation states by hand, which is a common cause of wrong reaction mechanisms.
target:
- metric: Mean absolute error of predicted pKa values for catalytic residues, against experimental pKa values on held-out enzymes
  goal: ≤ 1.0 pH unit
- metric: Fraction of catalytic residues with the correct charged or neutral state at pH 7, held-out enzymes
  goal: ≥ 90%
- metric: Time per enzyme of 500 residues, one 8-core CPU node
  goal: ≤ 2 min
compute: Calibration uses a few CPU-days of electrostatics calculations on published enzymes. Each prediction runs in minutes.
starting_points:
- name: Protein Data Bank
  url: https://www.rcsb.org
  note: Enzyme structures used as inputs and as held-out test cases.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Catalytic residues often change their charge state during a reaction. A histidine or an aspartate can gain or lose a proton depending on its surroundings, and the shift in its pKa, the pH at which it is half charged, can be several units from the value in water. Starting a reaction model with the wrong state gives a wrong mechanism, even when the quantum calculation itself is correct.

Predicting these shifts is harder than it looks. Buried residues feel electrostatic effects from the rest of the protein and from bound ligands, and those effects depend on the local shape, which can change during a reaction. Simple empirical rules miss the cases where a single charged neighbour dominates, and continuum electrostatic methods need careful choices of dielectric constants.

The problem asks for a tool that takes an enzyme structure and returns the pKa of each catalytic residue, with the likely protonation state at a given pH. It should be checked against experimental pKa values, and it should flag residues where the prediction depends strongly on the model choices.

## Why it matters

Enzyme modellers and drug design teams need the right protonation state before they build a QM/MM model. On day one, a team would run the tool on an enzyme and check which residues need to be charged in its reaction model.

## The benchmark

Status: **needed**.

Reference values are experimental pKa measurements for catalytic residues in enzymes, taken from published studies and from measured titration curves. Enzymes are held out by family. A blind set of enzymes with measured pKa values, held back by the benchmark keepers, gives the final score. The harness reports pKa error, correctness of the charge state at pH 7, and time per enzyme on one 8-core CPU node.

## What exists today

Empirical pKa predictors are open and fast, and continuum electrostatics tools give physics-based estimates for buried residues. Their errors for catalytic residues are often larger than for surface residues, and few tools are checked on enzymes specifically. Combining the two approaches helps but is not standard practice.

## Where to start

Compute continuum electrostatic pKa shifts for catalytic residues with a few dielectric choices. Train a correction model on experimental pKa values from enzymes outside the test set. Report the spread across dielectric choices as a flag for uncertain residues. Keep the pipeline in one script, so it can be rerun as the structure changes.

## What counts

Full credit needs the pKa error and charge-state targets on the blind set, with the runtime target on one 8-core node. Partial credit goes to a tool that meets the charge-state target and flags the residues where the spread across models is large.
