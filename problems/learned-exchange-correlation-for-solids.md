---
id: learned-exchange-correlation-for-solids
title: Learned exchange-correlation functional for solid band gaps
short: A trained approximation for the hard part of the electron energy, built to give band gaps and magnetic moments of solids closer to measured values.
field: materials
tags:
- exchange-correlation
- density-functional-theory
- machine-learning
- band-gap
- solids
difficulty: 70
benchmark: needed
status: open
reviewed: false
unlocks: Screening groups could get accurate gaps and moments for solids at the cost of a standard calculation, without choosing a functional by hand for each class.
target:
- metric: Band gaps of 100 held-out solids against measured gaps
  goal: Mean absolute error ≤ 0.2 eV
- metric: Cohesive energies of 30 held-out solids against high-accuracy reference values
  goal: Error ≤ 0.1 eV per atom
- metric: Wall time for a 100-atom cell, one H100 GPU, same cost as the standard functional on the same hardware
  goal: ≤ 1.5 times the standard cost
compute: Training needs high-accuracy reference data on many solids, which is costly to generate. Once the functional is trained, its use costs about the same as a standard functional.
starting_points: []
proposed_by: simulateverything
added: '2026-11-30'
---

## The short version

The exchange-correlation functional is the part of density functional theory that stands in for the hard quantum effects between electrons. Its exact form is unknown, and every common approximation has known failures. Band gaps are often too small, and magnetic moments and cohesive energies can be off too. Hybrid functionals fix some of this at high cost.

A learned functional could be trained on measured gaps, moments and high-accuracy energies, and then used at the cost of a standard functional. The risk is that it fits the training data and fails elsewhere, and that a learned term breaks the physics that a functional must satisfy.

The ask is a learned exchange-correlation term for solids, which keeps the key exact conditions, gives band gaps and cohesive energies within the limits on held-out solids, and costs about the same as a standard functional on one GPU.

## Why it matters

Computational materials groups who screen solids for many properties would use it on day one. They would switch their screening to the learned functional, and rank candidates with more accurate gaps and energies at the same cost.

## The benchmark

Status: **needed**.

Reference data are measured band gaps from published compilations, and high-accuracy cohesive energies from quantum Monte Carlo or coupled-cluster reference calculations on solids. The benchmark keepers hold back 100 solids for gaps and 30 for cohesive energies, which are not released. The harness reports the errors on the held-out sets and the timing on one H100 GPU, against the standard functional.

## What exists today

Hybrid functionals and meta-GGA functionals improve band gaps for many solids, but they cost more or fail for some classes. Machine-learned functionals have been tested on molecules and on small sets of solids, with promising results. A learned functional that is tested on a large held-out set of solids, and keeps the exact conditions, is not known to me as an open tool.

## Where to start

Begin with a published set of measured gaps and high-accuracy cohesive energies, and split it into training and held-out sets by class of solid. Fit a learned correction to the exchange-correlation energy density with the exact conditions built in, such as the correct uniform-gas limit. Check the errors on the held-out set and the cost on one GPU. Report the failures by class, since a good average can hide them.

## What counts

Meeting the target needs the band gap error, the cohesive energy error and the cost together. Partial results are a learned term that keeps the exact conditions and improves gaps on one class of solids, and a cost test on one GPU.
