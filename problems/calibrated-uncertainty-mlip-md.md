---
id: calibrated-uncertainty-mlip-md
title: Calibrated uncertainty that flags unreliable atoms in machine-learned MD
short: A way for a machine-learned potential to warn when a simulation enters a region where its predictions can no longer be trusted.
field: materials
tags:
- uncertainty-quantification
- machine-learned-potentials
- molecular-dynamics
- calibration
- reliability
difficulty: 48
benchmark: needed
status: open
reviewed: false
unlocks: Long simulations could stop or retrain themselves when they meet unfamiliar atomic environments, so a wrong energy no longer slips silently into a published result.
target:
- metric: 'Recall: share of atoms with DFT force error above 0.2 eV/Å that the flag catches, on 10⁴ blind configurations'
  goal: ≥ 95 %
- metric: 'False-alarm rate: share of atoms with DFT force error below 0.05 eV/Å that are flagged, same configurations'
  goal: ≤ 5 %
- metric: Overhead of the uncertainty estimate relative to the potential alone, one H100 GPU, 10⁶-atom system
  goal: ≤ 20 %
- metric: 'Pass/fail: flag raised before energy drift exceeds 1 % in at least 9 of 10 known blow-up molecular dynamics runs'
  goal: Pass
compute: 'Modest: a few GPU-hours to calibrate on a validation set, plus DFT labels for a few thousand validation structures.'
starting_points:
- name: MACE
  url: https://github.com/ACEsuit/mace
  note: A machine-learned potential code into which a committee or distance-based uncertainty can be added.
- name: LAMMPS
  url: https://github.com/lammps/lammps
  note: Runs the molecular dynamics in which the flag must work.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

A machine-learned potential predicts energies and forces, but it is accurate only near the structures it was trained on. When a molecular dynamics run wanders into a new local arrangement of atoms, the prediction can be wrong, and the run may look normal until it fails. Many models report an uncertainty number, but these numbers are often poorly matched to the real error.

This problem asks for an atom-level uncertainty estimate that is calibrated. When it flags an atom, the force error should usually be large. When it does not, the error should usually be small. The estimate should cost only a small fraction of the potential's own run time, so it can be used at every step.

The difficulty is that the estimate must work for configurations far from the training data, which are exactly where calibration is hardest to check.

## Why it matters

Teams running long simulations of alloys or ceramics with machine-learned potentials need to know when a result can be trusted. On day one they would switch the flag on for production runs, and use it to choose which configurations to send back to DFT for retraining.

## The benchmark

Status: **needed**.

Reference forces come from DFT with the same settings as the training data, on configurations sampled from molecular dynamics at several temperatures, including high-temperature runs outside the training set. The main score uses 10⁴ blind configurations generated after the code is frozen and labelled by the benchmark keepers. The harness reports recall, false-alarm rate, overhead on one H100 GPU for a 10⁶-atom system, and the outcome of known blow-up runs.

## What exists today

Committee methods, Bayesian estimates and distance-based estimates are common in machine-learned potentials, and some codes report them during runs. These estimates are often checked only on configurations similar to the training data, and few are tested on structures far from it. Calibration across very different structures remains an open problem, and no standard benchmark for flagging failures in molecular dynamics has been adopted.

## Where to start

Train a committee of five models on the same data with different seeds, and compare their disagreement with the true force error on a validation set. Fit a simple monotone map from disagreement to the probability that the error is large. Test whether the flag holds at high temperatures. Add a second signal based on how far each atom's environment lies from training environments, and compare the two on blind data. Build a set of blow-up runs first, so the detector has real failures to catch.

## What counts

A solution meets the target if recall, false-alarm rate, overhead and blow-up detection all meet their goals on the blind set. Partial credit goes to a flag that is well calibrated on the validation set, or to one that warns in at least 9 of 10 blow-up runs even with a high false-alarm rate.
