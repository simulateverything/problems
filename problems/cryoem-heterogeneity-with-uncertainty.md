---
id: cryoem-heterogeneity-with-uncertainty
title: Cryo-EM maps of flexible molecules, with an error bar on each shape
short: A reconstruction method that separates the shapes a flexible molecule takes in cryo-EM data and says how sure it is about each one.
field: biology
tags:
- cryo-em
- heterogeneity
- uncertainty
- reconstruction
difficulty: 62
benchmark: needed
status: open
reviewed: false
unlocks: Structural biologists could see the full range of shapes a machine-like protein takes, and tell real motions from noise.
target:
- metric: Agreement of recovered conformations with ground-truth conformations on simulated cryo-EM datasets with known motion, correlation of per-particle pose and state
  goal: ≥ 0.9
- metric: Calibration of the reported per-map uncertainty against the error to the known simulated structure, held-out datasets
  goal: within 20% of the true error
- metric: Wall time for a 100,000-particle dataset at 3 Å, one H100 GPU
  goal: ≤ 24 h
compute: Developing and validating the method needs thousands of GPU-hours on simulated and public datasets. One reconstruction then needs about a day on one GPU.
starting_points:
- name: cryoDRGN
  url: https://github.com/ml-struct-bio/cryodrgn
  note: Open neural method for heterogeneous cryo-EM reconstruction, a base to extend with uncertainty.
- name: EMDB
  url: https://www.ebi.ac.uk/emdb
  note: Public archive of cryo-EM maps for benchmarks and comparison.
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

Cryo-electron microscopy takes thousands of pictures of the same molecule frozen in many orientations, and combines them into a three-dimensional map. Many molecules, such as molecular machines, do not sit still. They take several shapes, and the pictures mix them. A single averaged map blurs the motion, and that blur can hide the function.

Recovering the separate shapes is hard. Each picture has very little signal, the orientations must be found at the same time, and the number of shapes is not known in advance. Current methods can show a set of shapes, but they seldom say how sure they are about each one, or how much of the spread is real and how much is noise.

The problem asks for a reconstruction method that takes raw particle images of a flexible molecule and returns a set of three-dimensional states with the population of each, along with a calibrated uncertainty for each state. It should say when the data cannot separate two states.

## Why it matters

Structural biology groups working on molecular machines and drug targets need to know which shapes a molecule takes, and how often. On day one, a lab would process its own dataset and compare the states to find the shape a drug could lock.

## The benchmark

Status: **needed**.

Ground truth comes from simulated cryo-EM datasets built from known structures and motions, a standard way to test heterogeneity methods, plus published datasets with reference maps from the EMDB. Datasets are held out, and a blind set of simulated datasets with motions unknown to the developers, held back by the benchmark keepers, gives the final score. The harness reports state recovery, uncertainty calibration, and wall time on one H100 GPU.

## What exists today

Several open methods recover continuous or discrete heterogeneity from cryo-EM data, and some are widely used. They can recover broad motions well, but subtle states are often missed, and the reported uncertainty is usually not calibrated. Comparisons between methods are limited by the lack of shared blind test sets.

## Where to start

Extend a neural heterogeneity method with an ensemble over random seeds to estimate state-level uncertainty. Use simulated datasets with known motions to tune the number of states. Calibrate the reported error against the simulated truth, and check on datasets with motions held out from tuning. Report where the states cannot be separated.

## What counts

Full credit needs the state recovery, calibration and runtime targets on the blind set. Partial credit goes to a method that meets the calibration target on large motions and reports which subtle states it cannot separate.
